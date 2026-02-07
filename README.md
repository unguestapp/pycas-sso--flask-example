# PyCAS-SSO - Flask Example

A Flask web application example demonstrating CAS (Central Authentication Service) Single Sign-On (SSO) integration using the [pycas-sso](https://github.com/unguestapp/pycas-sso) library.

## Overview

This project provides a Flask application example that integrates with a CAS server for authentication. It showcases how to implement secure user authentication using the CAS 2.0 protocol with the `pycas-sso` library.

## Requirements

- Python 3.10+
- Flask
- python-decouple
- pycas-sso (with requests client)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd pycas-sso-flask
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Rename `example.env` to `.env`.

5. Edit `.env` with your settings.

## Usage

### Running the Application

```bash
flask --app main run --host=0.0.0.0 --port=8000
```

The application will be available at `http://localhost:8000`

## Support

For issues or questions related to `pycas-sso`, refer to the [pycas-sso documentation](https://pycas-sso.readthedocs.io/en/latest/example/flask.html).
