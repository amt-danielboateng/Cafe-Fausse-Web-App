import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Separator } from "@/components/ui/separator";

const menuCategories = [
  {
    title: "Starters",
    items: [
      {
        name: "Bruschetta",
        description: "Fresh tomatoes, basil, olive oil, and toasted baguette slices",
        price: "$8.50"
      },
      {
        name: "Caesar Salad",
        description: "Crisp romaine with homemade Caesar dressing",
        price: "$9.00"
      }
    ]
  },
  {
    title: "Main Courses",
    items: [
      {
        name: "Grilled Salmon",
        description: "Served with lemon butter sauce and seasonal vegetables",
        price: "$22.00"
      },
      {
        name: "Ribeye Steak",
        description: "12 oz prime cut with garlic mashed potatoes",
        price: "$28.00"
      },
      {
        name: "Vegetable Risotto",
        description: "Creamy Arborio rice with wild mushrooms",
        price: "$18.00"
      }
    ]
  },
  {
    title: "Desserts",
    items: [
      {
        name: "Tiramisu",
        description: "Classic Italian dessert with mascarpone",
        price: "$7.50"
      },
      {
        name: "Cheesecake",
        description: "Creamy cheesecake with berry compote",
        price: "$7.00"
      }
    ]
  },
  {
    title: "Beverages",
    items: [
      {
        name: "Red Wine (Glass)",
        description: "A selection of Italian reds",
        price: "$10.00"
      },
      {
        name: "White Wine (Glass)",
        description: "Crisp and refreshing",
        price: "$9.00"
      },
      {
        name: "Craft Beer",
        description: "Local artisan brews",
        price: "$6.00"
      },
      {
        name: "Espresso",
        description: "Strong and aromatic",
        price: "$3.00"
      }
    ]
  }
];

const Menu = () => {
  return (
    <main className="min-h-screen pt-24 pb-16 bg-background">
      <div className="container mx-auto px-4">
        <header className="text-center mb-12">
          <h1 className="text-5xl font-bold mb-4 text-primary">Our Menu</h1>
          <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
            Discover our carefully crafted selection of Italian-inspired dishes, 
            prepared with the finest ingredients and served with passion.
          </p>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 max-w-6xl mx-auto">
          {menuCategories.map((category, idx) => (
            <Card key={idx} className="shadow-elegant border-border/50 transition-smooth hover:shadow-gold">
              <CardHeader className="bg-gradient-to-br from-primary/5 to-accent/5">
                <CardTitle className="text-2xl text-primary">{category.title}</CardTitle>
              </CardHeader>
              <CardContent className="pt-6">
                <div className="space-y-6">
                  {category.items.map((item, itemIdx) => (
                    <div key={itemIdx}>
                      <div className="flex justify-between items-start mb-2">
                        <h3 className="font-semibold text-lg">{item.name}</h3>
                        <span className="text-accent font-semibold ml-4">{item.price}</span>
                      </div>
                      <p className="text-sm text-muted-foreground">{item.description}</p>
                      {itemIdx < category.items.length - 1 && (
                        <Separator className="mt-4" />
                      )}
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </main>
  );
};

export default Menu;
