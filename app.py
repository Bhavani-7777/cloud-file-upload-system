import boto3
from flask import Flask, request, render_template

app = Flask(__name__)

s3 = boto3.client('s3')

BUCKET_NAME = 'your-bucket-name'

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            s3.upload_fileobj(file, BUCKET_NAME, file.filename)
            return "File uploaded successfully"
    return render_template('upload.html')

if __name__ == '__main__':
    app.run(debug=True)