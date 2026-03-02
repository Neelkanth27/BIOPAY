import "react-responsive-carousel/lib/styles/carousel.min.css";
import React from "react";
import { Carousel as OriginalCarousel } from "react-responsive-carousel";

const Carousel = OriginalCarousel as unknown as React.ComponentType<any>;

const ImageCarousel: React.FC = () => {
  return (
    <div className="w-full h-screen overflow-hidden">
      <Carousel
        autoPlay
        infiniteLoop
        showThumbs={false}
        showStatus={false}
        interval={3000}
        transitionTime={800}
        showIndicators={false}
        className="w-full h-full"
      >
        <div>
          <img
            src="/banner1.jpg"
            alt="Banner 1"
            className="w-full h-screen object-cover"
          />
        </div>
        <div>
          <img
            src="/banner2.jpg"
            alt="Banner 2"
            className="w-full h-screen object-cover"
          />
        </div>
        <div>
          <img
            src="/banner3.jpg"
            alt="Banner 3"
            className="w-full h-screen object-cover"
          />
        </div>
      </Carousel>
    </div>
  );
};

export default ImageCarousel;
