from src.crop_pieces import crop_pieces
from src.measure_cv import measure
from src.rqd import calculate_rqd


def analyze(image_path):

    # Step 1: Detect & Crop Core Pieces
    crop_result = crop_pieces(image_path)

    # Step 2: Measure Core Pieces
    measurement = measure()

    # Step 3: Calculate Estimated RQD
    rqd = calculate_rqd(
        measurement["total_detected_length"],
        measurement["total_valid_length"]
    )

    # Step 4: Return everything
    return {

        "detections": crop_result["detections"],
        "annotated_image": crop_result["annotated_image"],

        "pieces": measurement["pieces"],

        "total_detected_length":
            measurement["total_detected_length"],

        "total_valid_length":
            measurement["total_valid_length"],

        "estimated_rqd":
            rqd["estimated_rqd"],

        "quality":
            rqd["quality"]

    }


if __name__ == "__main__":

    result = analyze("temp/input.jpg")

    print("\nPipeline Output\n")

    print(result)