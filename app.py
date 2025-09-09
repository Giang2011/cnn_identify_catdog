import gradio as gr
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image
import numpy as np

model = load_model("cat_dog_model.h5")

def predict(img):
    if isinstance(img, np.ndarray):
        img = Image.fromarray(img)

    img = img.resize((64,64))
    img_array = np.expand_dims(np.array(img)/255.0, axis=0)
    prediction = model.predict(img_array)
    return "Dog" if prediction[0][0] > 0.5 else "Cat"

gr.Interface(fn=predict, inputs="image", outputs="label").launch()