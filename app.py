from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

tasks = []

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Todo App</title>

    <!-- Bootstrap -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

    <style>
        body {
            background: #f4f6f9;
        }
        .completed {
            text-decoration: line-through;
            color: gray;
        }
    </style>
</head>

<body>

<div class="container mt-5">
    <h2 class="text-center mb-4">📝 My To-Do App</h2>

    <!-- Add Task -->
    <form method="POST" action="/add" class="d-flex mb-4">
        <input type="text" name="task" class="form-control me-2" placeholder="Enter new task..." required>
        <button class="btn btn-success">Add</button>
    </form>

    <!-- Task List -->
    <ul class="list-group">
        {% for task in tasks %}
        <li class="list-group-item d-flex justify-content-between align-items-center">

            <div>
                <a href="/complete/{{loop.index0}}" class="btn btn-sm btn-outline-primary me-2">✔</a>

                <span class="{{ 'completed' if task.done else '' }}">
                    {{ task.text }}
                </span>
            </div>

            <a href="/delete/{{loop.index0}}" class="btn btn-danger btn-sm">Delete</a>
        </li>
        {% endfor %}
    </ul>

</div>

</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(html, tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    tasks.append({"text": task, "done": False})
    return redirect(url_for('index'))

@app.route('/delete/<int:index>')
def delete(index):
    tasks.pop(index)
    return redirect(url_for('index'))

@app.route('/complete/<int:index>')
def complete(index):
    tasks[index]["done"] = not tasks[index]["done"]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)