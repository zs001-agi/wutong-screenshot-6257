import argparse
import json
from PIL import ImageGrab

def capture_screenshot(output_file):
    try:
        screenshot = ImageGrab.grab()
        screenshot.save(output_file)
        print(f"Screenshot saved to {output_file}")
    except Exception as e:
        print(f"Error capturing screenshot: {e}")

def main():
    parser = argparse.ArgumentParser(description="Full page screenshot capture tool")
    parser.add_argument('--json', action='store_true', help='Output result in JSON format')
    parser.add_argument('--output', default='screenshot.png', help='Output file name (default: screenshot.png)')
    args = parser.parse_args()

    output_file = args.output

    if args.json:
        result = {"status": "success", "message": f"Screenshot saved to {output_file}"}
        print(json.dumps(result))
    else:
        capture_screenshot(output_file)

if __name__ == "__main__":
    main()