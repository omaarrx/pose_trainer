#  Class to Apply Exponential Moving Average (EMA) Smoothing on All Pose Keypoints

class EMASmoother:
    def __init__(self, alpha=0.3, num_keypoints=33):
        # Smoothing factor (0 < alpha < 1); lower means more smoothing
        self.alpha = alpha

        # Holds previous frame's smoothed keypoints for comparison 
        self.prev_keypoints = None

        # Total number of keypoints to smooth (BlazePose has 33)
        self.num_keypoints = num_keypoints

    def smooth(self, keypoints):
        """
        keypoints: list of (x, y, z, visibility) for each keypoint
        returns: smoothed list of keypoints
        """
        if self.prev_keypoints is None:
            self.prev_keypoints = keypoints
            return keypoints

        smoothed = []
        # Loop over all keypoints (0 to 32)
        for i in range(self.num_keypoints):
            # Apply EMA for each component (x, y, z, visibility)
            smoothed_kp = tuple(
                self.alpha * keypoints[i][j] + (1 - self.alpha) * self.prev_keypoints[i][j]
                for j in range(4)  # x, y, z, visibility
            )
            smoothed.append(smoothed_kp)
 # Save current smoothed result for use in the next frame
        self.prev_keypoints = smoothed
        return smoothed
