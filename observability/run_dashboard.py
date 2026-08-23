import ssl
import sys

# Disable the Windows certificate store probing that causes the ASN1 crash
def patched_load_default_certs(self, purpose=ssl.Purpose.SERVER_AUTH):
    return None

ssl.SSLContext.load_default_certs = patched_load_default_certs

# Boot Streamlit
from streamlit.web.cli import main

if __name__ == "__main__":
    sys.argv = ["streamlit", "run", "dashboard.py"]
    sys.exit(main())