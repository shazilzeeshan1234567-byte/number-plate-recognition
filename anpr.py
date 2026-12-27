import sys
import cv2
import easyocr

path = sys.argv[1] if len(sys.argv) > 1 else "car.jpg"
img = cv2.imread(path)
if img is None:
    sys.exit(f"Photo nahi mili: {path}. car.jpg isi folder mein rakhein.")

img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
reader = easyocr.Reader(["en"], gpu=False)
allow = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-"

found = 0
for box, text, conf in reader.readtext(img, allowlist=allow):
    if conf < 0.2:
        continue
    found += 1
    p1 = tuple(map(int, box[0]))
    p2 = tuple(map(int, box[2]))
    cv2.rectangle(img, p1, p2, (0, 255, 0), 2)
    cv2.putText(img, text, (p1[0], max(p1[1] - 8, 20)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    print(text, round(float(conf), 2))

cv2.imwrite("result.jpg", img)
print(f"{found} text mila. result.jpg save ho gayi.")
