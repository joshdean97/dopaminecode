# core/__init__.py
from flask import Flask, render_template, request, jsonify
from .data import types, questions
from .helpers import score_axis, classify_axis, build_code


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return render_template("home.html")

    @app.route("/quiz", methods=["GET"])
    def quiz():
        # pass questions to template
        return render_template("quiz.html", questions=questions)

    @app.route("/result", methods=["POST"])
    def result():
        """
        This handles form submits from the Jinja frontend.
        The form will send inputs like drive_0, drive_1, ...
        """
        axis_scores = {}
        axis_levels = {}

        # build answers per axis from form
        for axis, qlist in questions.items():
            answers = []
            for idx, _ in enumerate(qlist):
                field_name = f"{axis}_{idx}"
                raw_val = request.form.get(field_name)
                if raw_val is None:
                    return "Missing answer for field " + field_name, 400
                try:
                    val = int(raw_val)
                except ValueError:
                    return "Invalid answer for field " + field_name, 400
                answers.append(val)

            total = score_axis(answers, qlist)
            axis_scores[axis] = total
            axis_levels[axis] = classify_axis(total)

        code = build_code(axis_levels)
        matched = next((t for t in types if t["code"] == code), None)

        return render_template(
            "result.html",
            code=code,
            axis_scores=axis_scores,
            axis_levels=axis_levels,
            archetype=matched,
        )

    # keep your JSON API too, if you want to hit it from JS
    @app.route("/api/result", methods=["POST"])
    def api_result():
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON payload provided"}), 400

        axis_scores = {}
        axis_levels = {}

        for axis, qlist in questions.items():
            if axis not in data:
                return jsonify({"error": f"Missing answers for axis '{axis}'"}), 400
            answers = data[axis]
            total = score_axis(answers, qlist)
            axis_scores[axis] = total
            axis_levels[axis] = classify_axis(total)

        code = build_code(axis_levels)
        matched = next((t for t in types if t["code"] == code), None)

        return jsonify(
            {
                "code": code,
                "axis_scores": axis_scores,
                "axis_levels": axis_levels,
                "archetype": matched,
            }
        )

    return app
