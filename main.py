from flask import Flask, request, session, redirect, url_for
from decouple import config

from pycas_sso.cas import CASClient
from pycas_sso.errors import CASServiceAuthenticationFailure

app = Flask(__name__)
app.secret_key = b'supersecretkey'  # Replace with a secure random key in production

@app.route('/')
def homepage():
    return "Welcome to the Homepage!"


@app.route('/login')
def login():
    if not session.get('authenticated', False):
        # Try to retrieve ticket from querystring or set ticket to None
        ticket = request.args.get('ticket', None)

        # Create a new CAS client using ContextManager and pycas_sso.CASClient.create
        with CASClient.create(
            config('CAS_ENDPOINT'), config('SERVICE_URL'), config('LOGIN_URL')
        ) as client:
            
            # If ticket argument is not present, redirect the user to CAS login form
            if ticket is None:
                # Retrieve CAS login form url and redirect the user
                login_form_url = client.login_form_url()
                return redirect(login_form_url)

            try:
                # Send a validation request to the CAS service using CAS 2.0 protocol 
                # and store the data from the response.
                validate_data = client.service_validate(ticket)

                # Set user's session
                session['authenticated'] = True
                session['username'] = validate_data.username
            except CASServiceAuthenticationFailure as err:
                # If validation failed, display an error
                return f"Authentication failed: {err}", 401

    return redirect(url_for('protected'))


@app.route('/logout')
def logout():
    # Clear user's session
    session.clear()

    with CASClient.create(
        config('CAS_ENDPOINT'), config('SERVICE_URL'), config('LOGIN_URL')
    ) as client:
        # Retrieve CAS service logout URL and redirect the user
        logout_url = client.logout_url()
        return redirect(logout_url)


@app.route('/protected')
def protected():
    # Get 'authenticated' from session or return False if not exists
    if not session.get('authenticated', False):
        # Return HTTP 401: Unauthorized
        return "Access denied. Please log in first.", 401

    # Retrieve the username from session
    username = session['username']
    
    # Display a message with the username
    return f"Welcome to the protected page, {username}!"