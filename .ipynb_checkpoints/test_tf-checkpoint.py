import tensorflow as tf
print(tf.__version__)
try:
    from tensorflow import keras
    print("tensorflow.keras imported successfully")
except ImportError as e:
    print(f"Error importing tensorflow.keras: {e}")
