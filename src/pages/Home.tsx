import { Link } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { ArrowRight, Award, Clock, MapPin, Phone } from "lucide-react";
import heroImage from "@/assets/hero-restaurant.jpg";


const Home = () => {
  return (
    <main className="min-h-screen">
      {/* Hero Section */}
      <section className="relative h-screen flex items-center justify-center overflow-hidden">
        <div 
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: `url(${heroImage})` }}
        >
          <div className="absolute inset-0 bg-gradient-to-b from-black/60 via-black/40 to-black/60" />
        </div>
        
        <div className="relative z-10 text-center text-white px-4 max-w-4xl mx-auto">
          <h1 className="text-5xl md:text-7xl font-bold mb-6 animate-fade-in">
            Café Fausse
          </h1>
          <p className="text-xl md:text-2xl mb-8 text-cream/90">
            Experience the art of fine Italian dining in the heart of Washington, DC
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link to="/reservations">
              <Button size="lg" className="gradient-elegant text-white border-0 hover:shadow-gold transition-smooth">
                Reserve a Table
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            </Link>
            <Link to="/menu">
              <Button size="lg" variant="outline" className="bg-white/10 backdrop-blur-sm border-white/30 text-white hover:bg-white/20">
                View Menu
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Restaurant Info */}
      <section className="py-16 bg-card">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
            <div className="p-6">
              <MapPin className="w-10 h-10 mx-auto mb-4 text-primary" />
              <h3 className="text-lg font-semibold mb-2">Location</h3>
              <p className="text-muted-foreground">
                1234 Culinary Ave, Suite 100<br />
                Washington, DC 20002
              </p>
            </div>
            
            <div className="p-6">
              <Phone className="w-10 h-10 mx-auto mb-4 text-primary" />
              <h3 className="text-lg font-semibold mb-2">Phone</h3>
              <p className="text-muted-foreground">
                (202) 555-4567
              </p>
            </div>
            
            <div className="p-6">
              <Clock className="w-10 h-10 mx-auto mb-4 text-primary" />
              <h3 className="text-lg font-semibold mb-2">Hours</h3>
              <p className="text-muted-foreground">
                Mon–Sat: 5:00 PM – 11:00 PM<br />
                Sunday: 5:00 PM – 9:00 PM
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Welcome Section */}
      <section className="py-20 bg-background">
        <div className="container mx-auto px-4 max-w-3xl text-center">
          <Award className="w-12 h-12 mx-auto mb-6 text-accent" />
          <h2 className="text-4xl font-bold mb-6">Welcome to Café Fausse</h2>
          <p className="text-lg text-muted-foreground mb-8 leading-relaxed">
            Founded in 2010 by Chef Antonio Rossi and restaurateur Maria Lopez, 
            Café Fausse blends traditional Italian flavors with modern culinary innovation. 
            Our mission is to provide an unforgettable dining experience that reflects both 
            quality and creativity.
          </p>
          <Link to="/about">
            <Button variant="outline" className="gradient-gold text-foreground border-0">
              Learn More About Us
              <ArrowRight className="ml-2 w-4 h-4" />
            </Button>
          </Link>
        </div>
      </section>
    </main>
  );
};

export default Home;
