# open docker in one terminal and run the following command to download the model to the local cache

# docker run --rm -v $(pwd)/models:/models huggingface/transformers python -c "from transformers import AutoModel; AutoModel.from_pretrained('distilbert/distilbert-base-uncased', cache_dir='/models')"    



from transformers import AutoModel

model = AutoModel.from_pretrained(
    "distilbert/distilbert-base-uncased",
    cache_dir="/models",
    local_files_only=True
)

print("Model loaded from local cache!")