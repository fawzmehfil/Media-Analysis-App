import os
import io
import base64
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend for server environments
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

from extract_transcript import extract_transcript
from analyze_with_gpt import (
    analyze_transcript_with_gpt,
    combine_hypotheses,
    analyze_csv_summary
)

load_dotenv()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def analyze():
    descriptions = []
    hypothesis = ""
    graph = None
    csv_description = None

    if request.method == 'POST':
        if 'analyze_videos' in request.form:
            uploaded_files = request.files.getlist('videos')
            for file in uploaded_files:
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)

                transcript = extract_transcript(filepath)
                if transcript.strip():
                    description = analyze_transcript_with_gpt(transcript, title=filename)
                    descriptions.append(description)
                else:
                    descriptions.append(f"(No transcript detected in {filename})")

            if descriptions:
                hypothesis = combine_hypotheses(descriptions)

        elif 'analyze_csv' in request.form:
            csv_file = request.files['csv']
            if csv_file and csv_file.filename.endswith('.csv'):
                df = pd.read_csv(csv_file)
                numeric_cols = df.select_dtypes(include='number').columns
                if len(numeric_cols) >= 2:
                    x_col, y_col = numeric_cols[:2]
                    X = df[[x_col]]
                    y = df[y_col]

                    model = LinearRegression()
                    model.fit(X, y)

                    plt.figure()
                    plt.scatter(X, y, label="Data")
                    plt.plot(X, model.predict(X), color='red', label="Regression Line")
                    plt.xlabel(x_col)
                    plt.ylabel(y_col)
                    plt.title("Linear Regression")
                    plt.legend()

                    buf = io.BytesIO()
                    plt.savefig(buf, format='png')
                    buf.seek(0)
                    graph = base64.b64encode(buf.read()).decode('utf-8')
                    plt.close()

                    regression_summary = f"""
This is a linear regression between "{x_col}" and "{y_col}".
The regression equation is: y = {model.coef_[0]:.2f}x + {model.intercept_:.2f}.
Here are the first few rows of data:
{df[[x_col, y_col]].head().to_string(index=False)}
"""
                    csv_description = analyze_csv_summary(regression_summary)
                else:
                    csv_description = "CSV must contain at least two numeric columns."

    return render_template(
        "index.html",
        descriptions=descriptions,
        hypothesis=hypothesis,
        graph=graph,
        csv_description=csv_description
    )

if __name__ == "__main__":
    app.run(debug=True)
