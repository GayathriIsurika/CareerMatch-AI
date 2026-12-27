
import pymupdf


def extract_pdf_text(uploaded_file):
    """
    Extract text from an uploaded PDF file.
    """

    try:
        # Read uploaded PDF as bytes
        pdf_bytes = uploaded_file.getvalue()

        if not pdf_bytes:
            raise ValueError("The uploaded file is empty.")

        # Open PDF from memory
        with pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        ) as document:

            if document.needs_pass:
                raise ValueError(
                    "Password-protected PDFs are not supported."
                )

            pages = []

            # Extract text from every page
            for page in document:
                page_text = page.get_text(
                    "text",
                    sort=True
                )

                pages.append(page_text)

            # Combine all pages
            full_text = "\n".join(pages)

        if not full_text.strip():
            raise ValueError(
                "No readable text found. "
                "Please upload a text-based PDF."
            )

        return full_text

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            "Unable to read the uploaded PDF."
        ) from error
