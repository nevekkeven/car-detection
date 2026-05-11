from image_segmenter import ImageSegmenter
from segmenter_model import SegmenterModel


def main():
    img_name = "images/DogLoup.jpg"
    segmenter = ImageSegmenter(SegmenterModel.FCN_RES_NET_101)
    segmenter.segment(img_name)

    segmenter = ImageSegmenter(SegmenterModel.DEEPLABV3_RES_NET_101)
    segmenter.segment(img_name)

if __name__ == "__main__":
    main()