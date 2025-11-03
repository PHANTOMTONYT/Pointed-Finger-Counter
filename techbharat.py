import cv2
import mediapipe as mp
import os
import numpy as np

class FingerCounter:
    def __init__(self):
        # Initialize MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils

        # Finger tip IDs for detection
        self.tip_ids = [4, 8, 12, 16, 20]  # Thumb, Index, Middle, Ring, Pinky

        # Load number images
        self.number_images = self.load_number_images()

    def load_number_images(self):
        """Load images for numbers 0-10 from the images folder"""
        images = {}
        # Get the directory where this script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        images_folder = os.path.join(script_dir, "number_images")

        # Create folder if it doesn't exist
        if not os.path.exists(images_folder):
            os.makedirs(images_folder)
            print(f"Created '{images_folder}' folder. Please add images named 0.png to 10.png")

        # Load images (including 0)
        for i in range(0, 11):
            img_path = os.path.join(images_folder, f"{i}.png")
            if os.path.exists(img_path):
                img = cv2.imread(img_path)
                if img is not None:
                    # Resize image to a standard size
                    images[i] = cv2.resize(img, (600, 600))
            else:
                # Create a placeholder image with the number
                images[i] = self.create_placeholder_image(i)

        return images

    def create_placeholder_image(self, number):
        """Create a placeholder image with the number displayed"""
        img = np.zeros((600, 600, 3), dtype=np.uint8)
        img[:] = (50, 50, 50)  # Dark gray background

        # Add the number text
        font = cv2.FONT_HERSHEY_SIMPLEX
        text = str(number)
        text_size = cv2.getTextSize(text, font, 10, 15)[0]
        text_x = (600 - text_size[0]) // 2
        text_y = (600 + text_size[1]) // 2

        cv2.putText(img, text, (text_x, text_y), font, 10, (0, 255, 0), 15)

        return img

    def count_fingers(self, landmarks, hand_label):
        """Count the number of raised fingers"""
        fingers = []

        # Thumb detection (INVERSE - different for left and right hand)
        if hand_label == "Right":
            # Right hand: thumb is counted when folded (tip is to the left of IP joint)
            if landmarks[self.tip_ids[0]][0] < landmarks[self.tip_ids[0] - 1][0]:
                fingers.append(1)
            else:
                fingers.append(0)
        else:
            # Left hand: thumb is counted when folded (tip is to the right of IP joint)
            if landmarks[self.tip_ids[0]][0] > landmarks[self.tip_ids[0] - 1][0]:
                fingers.append(1)
            else:
                fingers.append(0)

        # Other four fingers
        for id in range(1, 5):
            # Finger is raised if tip is higher than PIP joint
            if landmarks[self.tip_ids[id]][1] < landmarks[self.tip_ids[id] - 2][1]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers.count(1)

    def process_frame(self, frame):
        """Process a single frame and detect fingers"""
        # Flip the frame horizontally for a mirror view
        frame = cv2.flip(frame, 1)

        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Process the frame
        results = self.hands.process(rgb_frame)

        total_fingers = 0
        finger_names = ["Thumb", "Index", "Middle", "Ring", "Pinky"]

        # Draw only fingertips
        if results.multi_hand_landmarks:
            for hand_idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                # Get hand label (Left or Right)
                hand_label = results.multi_handedness[hand_idx].classification[0].label

                # Extract landmarks
                landmarks = []
                h, w, _ = frame.shape
                for lm in hand_landmarks.landmark:
                    landmarks.append([int(lm.x * w), int(lm.y * h)])

                # Count fingers for this hand
                finger_count = self.count_fingers(landmarks, hand_label)
                total_fingers += finger_count

                # Get which fingers are raised
                fingers = []
                # Thumb detection (INVERSE)
                if hand_label == "Right":
                    if landmarks[self.tip_ids[0]][0] < landmarks[self.tip_ids[0] - 1][0]:
                        fingers.append(1)
                    else:
                        fingers.append(0)
                else:
                    if landmarks[self.tip_ids[0]][0] > landmarks[self.tip_ids[0] - 1][0]:
                        fingers.append(1)
                    else:
                        fingers.append(0)

                # Other four fingers
                for id in range(1, 5):
                    if landmarks[self.tip_ids[id]][1] < landmarks[self.tip_ids[id] - 2][1]:
                        fingers.append(1)
                    else:
                        fingers.append(0)

                # Draw only the fingertips with different colors for raised/lowered
                for finger_idx, tip_id in enumerate(self.tip_ids):
                    tip_x, tip_y = landmarks[tip_id]

                    # Green circle for raised fingers, Red for lowered
                    if fingers[finger_idx] == 1:
                        color = (0, 255, 0)  # Green for raised
                        radius = 15
                    else:
                        color = (0, 0, 255)  # Red for lowered
                        radius = 10

                    # Draw filled circle for fingertip
                    cv2.circle(frame, (tip_x, tip_y), radius, color, -1)
                    # Draw outline
                    cv2.circle(frame, (tip_x, tip_y), radius, (255, 255, 255), 2)

                    # Label each fingertip with finger name
                    cv2.putText(
                        frame,
                        finger_names[finger_idx],
                        (tip_x - 30, tip_y - 20),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        (255, 255, 255),
                        1
                    )

                # Display hand label and finger count near the wrist
                wrist_x, wrist_y = landmarks[0]
                cv2.putText(
                    frame,
                    f"{hand_label}: {finger_count} fingers",
                    (wrist_x - 50, wrist_y + 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

        # Limit total fingers to 10
        total_fingers = min(total_fingers, 10)

        # Display total finger count with a nice background
        text = f"Total Fingers Raised: {total_fingers}"
        text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1.2, 3)[0]
        cv2.rectangle(frame, (5, 10), (text_size[0] + 25, 70), (0, 0, 0), -1)
        cv2.rectangle(frame, (5, 10), (text_size[0] + 25, 70), (255, 255, 255), 2)
        cv2.putText(
            frame,
            text,
            (15, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.2,
            (0, 255, 0),
            3
        )

        return frame, total_fingers

    def run(self):
        """Main loop to run the finger counter"""
        # Initialize webcam
        cap = cv2.VideoCapture(0)
        cap.set(3, 1280)  # Width
        cap.set(4, 720)   # Height

        print("Finger Counter Started!")
        print("Press 'q' to quit")

        current_number_image = None

        while True:
            success, frame = cap.read()
            if not success:
                print("Failed to read from camera")
                break

            # Process the frame
            processed_frame, finger_count = self.process_frame(frame)

            # Get the corresponding number image (including 0)
            if finger_count >= 0 and finger_count <= 10:
                current_number_image = self.number_images[finger_count]

            # Display the camera feed
            cv2.imshow("Finger Counter", processed_frame)

            # Display the number image if available
            if current_number_image is not None:
                cv2.imshow("Number Display", current_number_image)

            # Check for quit
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break

        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        self.hands.close()

def main():
    """Main function to run the application"""
    try:
        counter = FingerCounter()
        counter.run()
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure you have installed the required packages:")
        print("pip install opencv-python mediapipe numpy")

if __name__ == "__main__":
    main()
