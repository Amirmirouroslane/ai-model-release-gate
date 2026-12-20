# Format: (model_name, dataset, accuracy, latency_ms)
raw_runs = [
    ("ResNet", "CIFAR-10", 0.89, 22),
    ("VGG", "CIFAR-10", 0.82, 45),
    ("ViT", "CIFAR-10", 0.92, 38),
    ("ResNet", "ImageNet", 0.77, 25),
    ("ResNet", "CIFAR-10", 0.89, 22),  # duplicate
    ("VGG", "ImageNet", 0.71, 52),
    ("ViT", "ImageNet", 0.86, 41),
    ("ResNet", "MNIST", 1.15, 18),     # invalid: accuracy > 1.0
    ("VGG", "MNIST", -0.10, 40),       # invalid: accuracy < 0.0
    ("ViT", "CIFAR-10", 0.92, 38),     # duplicate
    ("ResNet", "MNIST", 0.99, 19),
    ("VGG", "MNIST", 0.96, 44),
    ("ViT", "MNIST", 0.98, 35),
    ("ViT", "ImageNet", 0.86, 41),     # duplicate
]

unique_runs = set(raw_runs)
duplicates_removed = len(raw_runs) - len(unique_runs)

invalid_count = 0
resnet_acc, resnet_lat = [], []
vgg_acc, vgg_lat = [], []
vit_acc, vit_lat = [], []

for model_name, dataset, accuracy, latency_ms in unique_runs:
    if accuracy < 0.0 or accuracy > 1.0:
        invalid_count += 1
        continue
    if model_name == "ResNet":
        resnet_acc.append(accuracy)
        resnet_lat.append(latency_ms)
    elif model_name == "VGG":
        vgg_acc.append(accuracy)
        vgg_lat.append(latency_ms)
    else:
        vit_acc.append(accuracy)
        vit_lat.append(latency_ms)

resnet_avg_acc = sum(resnet_acc) / len(resnet_acc) if resnet_acc else 0.0
resnet_avg_lat = sum(resnet_lat) / len(resnet_lat) if resnet_lat else 0.0
vgg_avg_acc = sum(vgg_acc) / len(vgg_acc) if vgg_acc else 0.0
vgg_avg_lat = sum(vgg_lat) / len(vgg_lat) if vgg_lat else 0.0
vit_avg_acc = sum(vit_acc) / len(vit_acc) if vit_acc else 0.0
vit_avg_lat = sum(vit_lat) / len(vit_lat) if vit_lat else 0.0

if resnet_avg_acc >= vgg_avg_acc and resnet_avg_acc >= vit_avg_acc:
    best_acc_model = "ResNet"
elif vgg_avg_acc >= resnet_avg_acc and vgg_avg_acc >= vit_avg_acc:
    best_acc_model = "VGG"
else:
    best_acc_model = "ViT"

if resnet_avg_lat <= vit_avg_lat and resnet_avg_lat <= vgg_avg_lat:
    fastest_model = "ResNet"
elif vgg_avg_lat <= resnet_avg_lat and vgg_avg_lat <= vit_avg_lat:
    fastest_model = "VGG"
else:
    fastest_model = "ViT"

approved_models = []
if resnet_avg_acc >= 0.85 and resnet_avg_lat <= 40:
    approved_models.append("ResNet")
if vgg_avg_acc >= 0.85 and vgg_avg_lat <= 40:
    approved_models.append("VGG")
if vit_avg_acc >= 0.85 and vit_avg_lat <= 40:
    approved_models.append("ViT")

print("===== AI Model Release Gate Report =====")
print(f"Duplicates removed   : {duplicates_removed}")
print(f"Invalid runs removed : {invalid_count}")
print(f"ResNet -> Accuracy: {resnet_avg_acc:.2f} | Latency: {resnet_avg_lat:.2f} ms")
print(f"VGG    -> Accuracy: {vgg_avg_acc:.2f} | Latency: {vgg_avg_lat:.2f} ms")
print(f"ViT    -> Accuracy: {vit_avg_acc:.2f} | Latency: {vit_avg_lat:.2f} ms")
print(f"Best Accuracy Model  : {best_acc_model}")
print(f"Fastest Model        : {fastest_model}")
print(f"Approved for Release : {approved_models}")