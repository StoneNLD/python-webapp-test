from flask import Flask, send_file, Response
from io import BytesIO
from PIL import Image

app = Flask(__name__)

@app.route('/test')
def test_image():
    # Genereer een eenvoudige 'eend' afbeelding
    img = Image.new('RGBA', (240, 180), (255, 255, 255, 0))
    from PIL import ImageDraw
    draw = ImageDraw.Draw(img)
    # Lichaam
    draw.ellipse((60, 80, 180, 150), fill=(255, 220, 40), outline=(0,0,0))
    # Hoofd
    draw.ellipse((140, 40, 200, 100), fill=(255, 220, 40), outline=(0,0,0))
    # Oog
    draw.ellipse((180, 65, 190, 75), fill=(0,0,0))
    # Snavel
    draw.polygon([(200,70),(220,80),(200,90)], fill=(255,140,0), outline=(0,0,0))
    # Staart
    draw.polygon([(60,110),(40,100),(60,130)], fill=(80,80,80), outline=(0,0,0))
    buf = BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)
    return send_file(buf, mimetype='image/png')

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Python Azure WebApp Test</title>
        <style>
            body { display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100vh; background: #f7f7f7; }
            .container { text-align: center; background: #fff; padding: 40px; border-radius: 16px; box-shadow: 0 2px 12px #0002; }
            h1 { color: #2c3e50; margin-bottom: 24px; }
            img { margin-top: 16px; border-radius: 8px; box-shadow: 0 1px 6px #0001; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Welkom bij de Python Azure WebApp Test</h1>
            <p>Hieronder zie je een vrolijke eend, gegenereerd met Python!</p>
            <img src="/test" alt="Eend" width="240" height="180">
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9090)
