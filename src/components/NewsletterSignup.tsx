import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { useToast } from "@/hooks/use-toast";

// API Configuration
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

const NewsletterSignup = () => {
  const [email, setEmail] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const { toast } = useToast();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    // Validate email
    if (!email || !email.includes("@")) {
      toast({
        title: "Invalid Email",
        description: "Please enter a valid email address.",
        variant: "destructive",
      });
      return;
    }

    // More thorough email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
      toast({
        title: "Invalid Email",
        description: "Please enter a valid email address.",
        variant: "destructive",
      });
      return;
    }

    setIsSubmitting(true);
    
    try {
      // Real API call to Flask backend
      const response = await fetch(`${API_URL}/newsletter/subscribe`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email: email.trim().toLowerCase() })
      });

      const result = await response.json();

      if (response.ok) {
        // Success - subscriber added
        toast({
          title: result.alreadySubscribed ? "Already Subscribed! 🎉" : "Success! 🎉",
          description: result.message,
        });
        
        // Clear email field only if new subscription
        if (!result.alreadySubscribed) {
          setEmail("");
        }
      } else {
        // Error from backend
        toast({
          title: "Subscription Failed",
          description: result.error || "Unable to subscribe. Please try again.",
          variant: "destructive",
        });
      }
    } catch (error) {
      // Network or connection error
      console.error('Newsletter subscription error:', error);
      toast({
        title: "Connection Error",
        description: "Unable to connect to the server. Please check your connection and try again.",
        variant: "destructive",
      });
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="flex gap-2">
      <Input
        type="email"
        placeholder="Your email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        className="bg-primary-foreground/10 border-primary-foreground/20 text-primary-foreground placeholder:text-primary-foreground/60"
        disabled={isSubmitting}
        required
      />
      <Button 
        type="submit" 
        variant="secondary"
        disabled={isSubmitting}
        className="whitespace-nowrap"
      >
        {isSubmitting ? "Subscribing..." : "Subscribe"}
      </Button>
    </form>
  );
};

export default NewsletterSignup;