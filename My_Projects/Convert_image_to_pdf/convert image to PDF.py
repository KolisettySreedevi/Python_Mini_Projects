import img2pdf
import os

# Image file path
filepath = "/Users/kolisettysreedevi/Documents/snuppy.jpeg"

# Output PDF path
output_pdf = os.path.join(
    os.path.dirname(filepath),
    "output.pdf"
)

if os.path.isfile(filepath):

    with open(output_pdf, "wb") as f:
        f.write(img2pdf.convert(filepath))

    print("PDF created successfully!")
    print("PDF saved at:", output_pdf)

    # Automatically open PDF
    os.system(f'open "{output_pdf}"')

else:
    print("Image file not found!")
