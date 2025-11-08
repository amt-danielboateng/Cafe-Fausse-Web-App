import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Award, Quote, Star } from "lucide-react";
import salmonDish from "@/assets/salmon-dish.jpg";
import steakDish from "@/assets/steak-dish.jpg";
import tiramisuDish from "@/assets/tiramisu.jpg";
import restaurantInterior from "@/assets/restaurant-interior.jpg";
import chefCooking from "@/assets/chef-cooking.jpg";
import heroImage from "@/assets/hero-restaurant.jpg";
import interior from "@/assets/gallery-cafe-interior.webp";
import ribeyeSteak from "@/assets/gallery-ribeye-steak.webp";
import specialEvent from "@/assets/gallery-special-event.webp";
import home from "@/assets/home-cafe-fausse.webp";
import beer from "@/assets/craft-beer.jpg";
import wine from "@/assets/red-wine.jpg";

const awards = [
  {
    title: "Culinary Excellence Award",
    year: "2022",
    icon: Award
  },
  {
    title: "Restaurant of the Year",
    year: "2023",
    icon: Star
  },
  {
    title: "Best Fine Dining Experience",
    subtitle: "Foodie Magazine",
    year: "2023",
    icon: Award
  }
];

const reviews = [
  {
    text: "Exceptional ambiance and unforgettable flavors.",
    source: "Gourmet Review"
  },
  {
    text: "A must-visit restaurant for food enthusiasts.",
    source: "The Daily Bite"
  }
];

const galleryImages = [
  { src: heroImage, alt: "Restaurant interior dining area", title: "Elegant Dining" },
  { src: salmonDish, alt: "Grilled salmon with seasonal vegetables", title: "Grilled Salmon" },
  { src: steakDish, alt: "Ribeye steak with mashed potatoes", title: "Ribeye Steak" },
  { src: restaurantInterior, alt: "Restaurant ambiance and decor", title: "Our Ambiance" },
  { src: tiramisuDish, alt: "Classic Italian tiramisu dessert", title: "Tiramisu" },
  { src: chefCooking, alt: "Chef preparing Italian cuisine", title: "Culinary Excellence" },
  { src: specialEvent, alt: "our amazing event", title: "Our amazing event" },
  { src: interior, alt: "Interior design", title: "Our interior" },
  { src: ribeyeSteak, alt: "Ribeye steak with mashed potatoes", title: "Steak" },
  { src: home, alt: "Premier Room Sale Event", title: "Classic room" },
  { src: beer, alt: "Our beer", title: "Craft Beer" },
  { src: wine, alt: "Our white wine", title: "White Wine" }

];

const Gallery = () => {
  return (
    <main className="min-h-screen pt-24 pb-16 bg-background">
      <div className="container mx-auto px-4">
        <header className="text-center mb-12">
          <h1 className="text-5xl font-bold mb-4 text-primary">Gallery</h1>
          <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
            Explore our restaurant through images of our dishes, ambiance, and the passion behind every plate
          </p>
        </header>

        {/* Photo Gallery */}
        <section className="mb-16">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {galleryImages.map((image, idx) => (
              <Card key={idx} className="overflow-hidden shadow-elegant transition-smooth hover:shadow-gold cursor-pointer group">
                <div className="relative aspect-square overflow-hidden">
                  <img 
                    src={image.src} 
                    alt={image.alt}
                    className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent opacity-0 group-hover:opacity-100 transition-smooth flex items-end p-4">
                    <h3 className="text-white font-semibold text-lg">{image.title}</h3>
                  </div>
                </div>
              </Card>
            ))}
          </div>
        </section>

        {/* Awards */}
        <section className="mb-16 max-w-5xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-8 text-primary flex items-center justify-center gap-3">
            <Award className="w-8 h-8 text-accent" />
            Awards & Recognition
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {awards.map((award, idx) => (
              <Card key={idx} className="text-center shadow-elegant border-2 border-accent/20 transition-smooth hover:shadow-gold">
                <CardHeader>
                  <award.icon className="w-12 h-12 mx-auto mb-4 text-accent" />
                  <CardTitle className="text-lg">{award.title}</CardTitle>
                  {award.subtitle && (
                    <p className="text-sm text-muted-foreground">{award.subtitle}</p>
                  )}
                </CardHeader>
                <CardContent>
                  <Badge variant="secondary" className="text-sm">
                    {award.year}
                  </Badge>
                </CardContent>
              </Card>
            ))}
          </div>
        </section>

        {/* Reviews */}
        <section className="max-w-4xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-8 text-primary flex items-center justify-center gap-3">
            <Quote className="w-8 h-8 text-accent" />
            Customer Reviews
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {reviews.map((review, idx) => (
              <Card key={idx} className="shadow-elegant transition-smooth hover:shadow-gold">
                <CardContent className="pt-6">
                  <Quote className="w-8 h-8 text-accent/50 mb-4" />
                  <p className="text-lg italic mb-4">"{review.text}"</p>
                  <p className="text-sm font-semibold text-primary">— {review.source}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </section>
      </div>
    </main>
  );
};

export default Gallery;
