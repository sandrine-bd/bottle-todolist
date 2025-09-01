from bottle import route, run, template

@route('/')
@route('/hello')
def hello():
    return "Hello World!"

@route('/hello/<name>')
def greet(name='Stranger'):
    return template('Hello {{name}}, how are you?', name=name)

if __name__ == '__main__':
    run(host='localhost', port=8080, debug=True, reloader=True)