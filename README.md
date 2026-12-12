# pi-color-match-arm

Raspberry Pi project: a camera compares the color of blocks at two positions, and a servo arm moves a bottle cap only when the colors match.

## How it works
1. The camera pan servo turns to position 1, and the Pi takes a picture.
2. It turns to position 2 and takes a second picture.
3. For each picture, Python and OpenCV find red, green and blue blocks using color ranges, then use the biggest outline and its center.
4. If both pictures show the same color, the arm picks up the cap and moves it to the drop-off spot. Otherwise it prints "Nah" and the arm stays still.

## Hardware and pins (GPIO)
- Camera pan servo: 26
- Arm base servo: 17
- Arm lift servo: 6
- Claw servo: 5
- Servos run from a separate battery pack with a shared ground.

## Servo ranges
- pan 0 to 1, base -1 to 0, lift 0.4 to 1, claw 0 to 1

## Tests run
- Matching colors: the arm moves.
- Different colors: the arm stays still.
- Nothing placed: the arm stays still.

## Limits
- The claw is too weak to lift the colored 1 cm blocks, so it moves a bottle cap.
- Servos use software PWM, which can twitch while the camera runs. Setting unused servos to `None` fixed most of it.

## Next steps
- Stronger battery, and hardware PWM for steadier pulses.
