from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/select', methods=['POST'])
def select_activities():
    activities = []
    names = request.form.getlist('name[]')
    start_times = request.form.getlist('start[]')
    end_times = request.form.getlist('end[]')

    for name, start, end in zip(names, start_times, end_times):
        try:
            s = int(start)
            e = int(end)
            if s < e:
                activities.append({'name': name.strip(), 'start': s, 'end': e})
        except:
            continue

    activities.sort(key=lambda x: x['end'])

    selected = []
    last_end = 0
    for act in activities:
        if act['start'] >= last_end:
            selected.append(act)
            last_end = act['end']

    return render_template('index.html', selected=selected, original=activities, sorted_activities=activities)

if __name__ == '__main__':
    app.run(debug=True)