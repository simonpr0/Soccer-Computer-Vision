from ultralytics import YOLO

model = YOLO('yolo26s')

results = model.predict('demoVideo/demo_video.mp4', save=True)

print(results[0])   # first frame
print('====================')
for box in results[0].boxes:
    print(box)