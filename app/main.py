from flask import request, jsonify
from app import create_app, make_celery
from app.tasks import calculate_pi_task

app = create_app()
celery = make_celery(app)

@app.route('/calculate_pi')
def calculate_pi_endpoint():
    n = request.args.get('n', default=10, type=int)
    task = calculate_pi_task.apply_async(args=[n])
    return jsonify({'task_id': task.id})

@app.route('/check_progress')
def check_progress():
    task_id = request.args.get('task_id')
    task = celery.AsyncResult(task_id)
    if task.state == 'PENDING':
        response = {'state': 'PENDING', 'progress': 0, 'result': None}
    elif task.state == 'PROGRESS':
        response = {
            'state': 'PROGRESS',
            'progress': task.info.get('progress', 0),
            'result': None
        }
    elif task.state == 'SUCCESS':
        response = {
            'state': 'FINISHED',
            'progress': 1.0,
            'result': task.info['result']
        }
    else:
        response = {'state': str(task.state), 'progress': 0, 'result': None}
    return jsonify(response)

@app.route('/')
def index():
    return jsonify({
        "endpoints": {
            "/calculate_pi?n=<digits>": "Start Pi calculation",
            "/check_progress?task_id=<id>": "Check progress"
        }
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
