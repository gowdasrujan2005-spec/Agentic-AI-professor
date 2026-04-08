from flask import Flask, request, render_template_string
from ai_agent import teach
from evaluator import evaluate

app = Flask(__name__)

HTML = """
<h2>Agentic AI Professor</h2>

<form method="post">
Topic: <input name="topic">
<input type="submit" value="Teach">
</form>

<form method="post">
Question: <input name="question"><br>
Answer: <input name="answer">
<input type="submit" value="Evaluate">
</form>

{% if lesson %}
<p><b>Lesson:</b> {{lesson}}</p>
{% endif %}

{% if result %}
<p><b>Result:</b> {{result}}</p>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    lesson = None
    result = None

    if request.method == "POST":
        if "topic" in request.form:
            lesson = teach(request.form["topic"])
        elif "answer" in request.form:
            result = evaluate(request.form["question"], request.form["answer"])

    return render_template_string(HTML, lesson=lesson, result=result)
if __name__ == "__main__":
    app.run(debug=True)
