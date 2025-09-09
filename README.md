# Cat & Dog Image Classification

This project uses a Convolutional Neural Network (CNN) to classify images as either a cat or a dog. It uses a pre-trained model and provides a web interface using Gradio for users to upload an image and see the prediction.

## Prerequisites

- Python 3.8+
- pip

## Installation

1.  **Clone the repository or download the source code.**

2.  **Navigate to the project directory:**
    ```bash
    cd identify_dog_cat_model_cnn
    ```

3.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv .venv
    ```
    Activate the virtual environment:
    - On Windows:
      ```bash
      .\.venv\Scripts\activate
      ```
    - On macOS/Linux:
      ```bash
      source .venv/bin/activate
      ```

4.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To start the application, run the following command in your terminal:

```bash
python app.py
```

This will launch a Gradio web interface. Open your web browser and go to the URL displayed in the terminal (usually `http://127.0.0.1:7860`) to use the application.

You can then upload an image of a cat or a dog to see the model's prediction.
