from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary storage (no database)
posts = [
    {
        "title": "My First Blog 🚀",
        "content": "This is my first blog post built using Flask. It helped me understand how frontend and backend connect."
    },
    {
        "title": "Why I Started Coding 💻",
        "content": "I started learning programming to build real-world projects. Flask made backend easier to understand."
    },
    {
        "title": "My Web Dev Journey 🌐",
        "content": "From HTML and CSS to Flask, I am learning how to build complete web applications step by step."
    },
    {
        "title": "Importance of Projects 📌",
        "content": "Building projects like this blog helps improve problem-solving and gives practical experience."
    },
    {
        "title": "Future Goals ✨",
        "content": "I want to build full-stack applications and improve my UI/UX design skills."
    }
]

@app.route('/')
def index():
    return render_template('index.html', posts=posts)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        posts.append({'title': title, 'content': content})
        return redirect('/')
    return render_template('create.html')

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(posts):
        posts.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)