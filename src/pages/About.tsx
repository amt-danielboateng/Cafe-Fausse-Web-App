import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Award, Heart, Users } from "lucide-react";

const About = () => {
  return (
    <main className="min-h-screen pt-24 pb-16 bg-background">
      <div className="container mx-auto px-4">
        <header className="text-center mb-12 max-w-3xl mx-auto">
          <h1 className="text-5xl font-bold mb-4 text-primary">About Café Fausse</h1>
          <p className="text-lg text-muted-foreground">
            A story of passion, tradition, and culinary excellence
          </p>
        </header>

        {/* Our Story */}
        <section className="max-w-4xl mx-auto mb-16">
          <Card className="shadow-elegant">
            <CardHeader className="bg-gradient-to-br from-primary/5 to-accent/5">
              <CardTitle className="text-3xl text-primary flex items-center gap-3">
                <Heart className="w-8 h-8" />
                Our Story
              </CardTitle>
            </CardHeader>
            <CardContent className="pt-6">
              <p className="text-lg leading-relaxed mb-4">
                Founded in 2010 by Chef Antonio Rossi and restaurateur Maria Lopez, 
                Café Fausse blends traditional Italian flavors with modern culinary innovation. 
                Our mission is to provide an unforgettable dining experience that reflects both 
                quality and creativity.
              </p>
              <p className="text-muted-foreground leading-relaxed">
                We believe in the power of exceptional food to bring people together. Every dish 
                that leaves our kitchen is crafted with care, using locally sourced ingredients 
                and time-honored techniques passed down through generations. Our commitment to 
                excellence has made Café Fausse a beloved destination for food enthusiasts 
                throughout Washington, DC.
              </p>
            </CardContent>
          </Card>
        </section>

        {/* Founders */}
        <section className="max-w-6xl mx-auto mb-16">
          <h2 className="text-3xl font-bold text-center mb-8 text-primary">Meet Our Founders</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <Card className="shadow-elegant transition-smooth hover:shadow-gold">
              <CardHeader className="bg-gradient-to-br from-primary/5 to-accent/5">
                <CardTitle className="text-2xl">Chef Antonio Rossi</CardTitle>
              </CardHeader>
              <CardContent className="pt-6">
                <p className="text-muted-foreground leading-relaxed">
                  Born in Naples, Italy, Chef Antonio brings over 25 years of culinary expertise 
                  to Café Fausse. Trained in some of Italy's finest restaurants, he combines 
                  traditional Italian techniques with innovative approaches to create dishes that 
                  honor his heritage while delighting modern palates. His passion for authentic 
                  flavors and commitment to quality ingredients has earned him numerous accolades 
                  throughout his career.
                </p>
              </CardContent>
            </Card>

            <Card className="shadow-elegant transition-smooth hover:shadow-gold">
              <CardHeader className="bg-gradient-to-br from-primary/5 to-accent/5">
                <CardTitle className="text-2xl">Maria Lopez</CardTitle>
              </CardHeader>
              <CardContent className="pt-6">
                <p className="text-muted-foreground leading-relaxed">
                  With a background in hospitality management and a keen eye for design, Maria 
                  has created the warm, sophisticated atmosphere that defines Café Fausse. Her 
                  vision was to establish a restaurant that serves not just exceptional food, but 
                  also provides an elegant environment where guests can create lasting memories. 
                  Maria's dedication to impeccable service and attention to detail ensures every 
                  visit to Café Fausse is extraordinary.
                </p>
              </CardContent>
            </Card>
          </div>
        </section>

        {/* Values */}
        <section className="max-w-5xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-8 text-primary">Our Values</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <Card className="text-center shadow-elegant">
              <CardHeader>
                <Award className="w-12 h-12 mx-auto mb-4 text-accent" />
                <CardTitle>Excellence</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground">
                  We never compromise on quality, from ingredients to service
                </p>
              </CardContent>
            </Card>

            <Card className="text-center shadow-elegant">
              <CardHeader>
                <Heart className="w-12 h-12 mx-auto mb-4 text-accent" />
                <CardTitle>Passion</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground">
                  Every dish is crafted with love and dedication to our craft
                </p>
              </CardContent>
            </Card>

            <Card className="text-center shadow-elegant">
              <CardHeader>
                <Users className="w-12 h-12 mx-auto mb-4 text-accent" />
                <CardTitle>Community</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground">
                  Locally sourced ingredients supporting our community
                </p>
              </CardContent>
            </Card>
          </div>
        </section>
      </div>
    </main>
  );
};

export default About;
