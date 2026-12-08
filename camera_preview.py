"""Read and display a USB camera on the local desktop."""

import argparse
import time

import cv2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", type=int, default=0, help="camera index")
    args = parser.parse_args()

    camera = cv2.VideoCapture(args.device)
    try:
        if not camera.isOpened():
            parser.exit(1, f"Cannot open camera {args.device}.\n")

        started = time.monotonic()
        frames = 0
        while True:
            ok, frame = camera.read()
            if not ok or frame is None:
                parser.exit(1, f"Cannot read frames from camera {args.device}.\n")

            frames += 1
            height, width = frame.shape[:2]
            fps = frames / max(time.monotonic() - started, 0.001)
            status = f"Camera {args.device} | {width}x{height} | {fps:.1f} FPS | Q to exit"
            cv2.putText(frame, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                        (0, 255, 255), 2, cv2.LINE_AA)
            cv2.imshow("USB Camera Preview", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
            if cv2.getWindowProperty("USB Camera Preview", cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
