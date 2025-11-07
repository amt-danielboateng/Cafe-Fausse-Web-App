import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { useToast } from "@/hooks/use-toast";
import { Calendar, Clock, Users, LogOut } from "lucide-react";
import { Pagination } from "@/components/Pagination";
import LoginForm from "@/components/LoginForm";

// API Configuration - change this to your backend URL
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

const Reservations = () => {
  const [formData, setFormData] = useState({
    customerName: '',
    email: "",
    phone: "",
    date: "",
    startTime: "",
    endTime: "",
    guests: "",
    newsletter: false,
    tableNumber: ""
  });

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [availableTables, setAvailableTables] = useState<number[]>([]);
  const [isCheckingTables, setIsCheckingTables] = useState(false);
  const [showTableSelection, setShowTableSelection] = useState(false);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [userEmail, setUserEmail] = useState("");
  const [isAdmin, setIsAdmin] = useState(false);
  const { toast } = useToast();

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value, type, checked } = e.target as HTMLInputElement;
    setFormData({
      ...formData,
      [name]: type === 'checkbox' ? checked : value
    });
    
    // Reset table selection when date/time changes
    if (name === 'date' || name === 'startTime' || name === 'endTime') {
      setFormData(prev => ({ ...prev, tableNumber: "" }));
      setAvailableTables([]);
      setShowTableSelection(false);
    }
  };

  const checkAvailableTables = async () => {
    if (!formData.date || !formData.startTime || !formData.endTime) {
      toast({
        title: "Missing Information",
        description: "Please select date, start time, and end time first.",
        variant: "destructive",
      });
      return;
    }

    setIsCheckingTables(true);
    try {
      const response = await fetch(`${API_URL}/available-tables`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          date: formData.date,
          time: formData.startTime,
          startTime: formData.startTime,
          endTime: formData.endTime
        })
      });

      const result = await response.json();

      if (response.ok) {
        setAvailableTables(result.available_tables);
        setShowTableSelection(true);
        // Reset table selection if previously selected table is no longer available
        if (formData.tableNumber && !result.available_tables.includes(parseInt(formData.tableNumber))) {
          setFormData(prev => ({ ...prev, tableNumber: "" }));
        }
        if (result.available_tables.length === 0) {
          toast({
            title: "No Tables Available",
            description: "All tables are booked for this time slot. Please select a different time.",
            variant: "destructive",
          });
        }
      } else {
        toast({
          title: "Error",
          description: result.error || "Failed to check table availability.",
          variant: "destructive",
        });
      }
    } catch (error) {
      toast({
        title: "Connection Error",
        description: "Unable to check table availability. Please try again.",
        variant: "destructive",
      });
    } finally {
      setIsCheckingTables(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Basic validation
    if (!formData.customerName || !formData.email || !formData.date || !formData.startTime || !formData.endTime || !formData.guests) {
      toast({
        title: "Missing Information",
        description: "Please fill in all required fields.",
        variant: "destructive",
      });
      return;
    }

    // Validate end time is after start time
    if (formData.startTime >= formData.endTime) {
      toast({
        title: "Invalid Time Range",
        description: "End time must be after start time.",
        variant: "destructive",
      });
      return;
    }

    // Email validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(formData.email)) {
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
      const response = await fetch(`${API_URL}/reservations`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          customerName: formData.customerName,
          email: formData.email,
          phone: formData.phone,
          date: formData.date,
          time: formData.startTime,
          startTime: formData.startTime,
          endTime: formData.endTime,
          guests: parseInt(formData.guests),
          newsletter: formData.newsletter,
          tableNumber: formData.tableNumber ? parseInt(formData.tableNumber) : null
        })
      });

      const result = await response.json();

      if (response.ok) {
        // Success - reservation created
        toast({
          title: "Reservation Confirmed!",
          description: `${result.message} Reservation ID: ${result.reservationId}.`,
        });
        if (isAuthenticated) {
          fetchReservations();
        }


        // Reset form
        setFormData({
          customerName: "",
          email: "",
          phone: "",
          date: "",
          startTime: "",
          endTime: "",
          guests: "",
          newsletter: false,
          tableNumber: ""
        });
        setAvailableTables([]);
        setShowTableSelection(false);
      } else {
        // Error from backend (e.g., fully booked)
        toast({
          title: "Reservation Failed",
          description: result.error || "Unable to complete your reservation. Please try a different time slot.",
          variant: "destructive",
        });
      }
    } catch (error) {
      // Network or connection error
      console.error('Reservation error:', error);
      toast({
        title: "Connection Error",
        description: "Unable to connect to the reservation system. Please check your connection and try again.",
        variant: "destructive",
      });
    } finally {
      setIsSubmitting(false);
    }
  };

  const [reservations, setReservations] = useState<any[]>([]);
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  const fetchReservations = async () => {
    if (!isAuthenticated) return;
    
    try {
      const token = localStorage.getItem('authToken');
      const res = await fetch(`${API_URL}/reservations/my`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      const data = await res.json();
      if (res.ok) {
        // Handle both old format (array) and new format (object with reservations)
        if (Array.isArray(data)) {
          setReservations(data);
          setIsAdmin(false);
        } else {
          setReservations(data.reservations || []);
          setIsAdmin(data.isAdmin || false);
        }
      } else if (res.status === 401) {
        handleLogout();
      }
    } catch (error) {
      console.error("Failed to fetch reservations", error);
      setReservations([]);
    }
  };

  const handleLogin = (token: string, email: string) => {
    setIsAuthenticated(true);
    setUserEmail(email);
    fetchReservations();
  };

  const handleLogout = () => {
    localStorage.removeItem('authToken');
    setIsAuthenticated(false);
    setUserEmail("");
    setIsAdmin(false);
    setReservations([]);
  };

  const canCancelReservation = (timeSlot: string) => {
    const reservationTime = new Date(timeSlot);
    const now = new Date();
    const timeDifference = reservationTime.getTime() - now.getTime();
    const minutesDifference = timeDifference / (1000 * 60);
    return minutesDifference > 15;
  };

  const deleteReservation = async (reservationId: number) => {
    try {
      const token = localStorage.getItem('authToken');
      const res = await fetch(`${API_URL}/reservations/${reservationId}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      
      if (res.ok) {
        toast({
          title: "Reservation Cancelled",
          description: "Your reservation has been successfully cancelled.",
        });
        fetchReservations();
      } else {
        toast({
          title: "Error",
          description: "Failed to cancel reservation.",
          variant: "destructive",
        });
      }
    } catch (error) {
      toast({
        title: "Error",
        description: "Unable to cancel reservation.",
        variant: "destructive",
      });
    }
  };

  const checkAuthStatus = async () => {
    const token = localStorage.getItem('authToken');
    if (!token) return;

    try {
      const res = await fetch(`${API_URL}/auth/verify`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ token })
      });
      const data = await res.json();
      if (res.ok) {
        setIsAuthenticated(true);
        setUserEmail(data.email);
      } else {
        localStorage.removeItem('authToken');
      }
    } catch (error) {
      localStorage.removeItem('authToken');
    }
  };

  useEffect(() => {
    checkAuthStatus();
  }, []);

  useEffect(() => {
    if (isAuthenticated) {
      fetchReservations();
      // Auto-fill email if logged in and form is empty
      if (!formData.email) {
        setFormData(prev => ({ ...prev, email: userEmail }));
      }
    }
  }, [isAuthenticated, userEmail]);

  return (
    <main className="min-h-screen pt-24 pb-16 bg-background relative">
      {isAuthenticated && (
        <Button variant="outline" onClick={handleLogout} className="fixed top-20 right-2.5 z-50">
          <LogOut className="w-4 h-4 mr-2" />
          Logout
        </Button>
      )}
      <div className="container mx-auto px-4 max-w-4xl">
        <header className="text-center mb-6">
          <h1 className="text-5xl font-bold text-primary mb-3">Reserve Your Table</h1>
          <p className="text-lg text-muted-foreground">
            Join us for an unforgettable dining experience. Book your table today.
          </p>
        </header>

        <Tabs defaultValue="create" className="w-full">
          <TabsList className="grid w-full grid-cols-2">
            <TabsTrigger value="create">Create Reservation</TabsTrigger>
            <TabsTrigger value="view">View Reservations</TabsTrigger>
          </TabsList>
          
          <TabsContent value="create" className="space-y-6">
            <Card className="shadow-elegant">
              <CardHeader className="bg-gradient-to-br from-primary/5 to-accent/5">
                <CardTitle className="text-2xl">Reservation Details</CardTitle>
                <CardDescription>
                  Please fill in your information to reserve a table
                </CardDescription>
              </CardHeader>
              <CardContent className="pt-6">
                <form onSubmit={handleSubmit} className="space-y-6">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div className="space-y-2">
                      <Label htmlFor="customerName">Full Name *</Label>
                      <Input
                        id="customerName"
                        name="customerName"
                        value={formData.customerName}
                        onChange={handleChange}
                        required
                        placeholder="John Doe"
                      />
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="email">Email Address *</Label>
                      <Input
                        id="email"
                        name="email"
                        type="email"
                        value={formData.email}
                        onChange={handleChange}
                        required
                        placeholder="john@example.com"
                      />
                    </div>
                  </div>

                  <div className="space-y-2">
                    <Label htmlFor="phone">Phone Number (Optional)</Label>
                    <Input
                      id="phone"
                      name="phone"
                      type="tel"
                      value={formData.phone}
                      onChange={handleChange}
                      placeholder="(202) 555-0123"
                    />
                  </div>

                  <div className="grid grid-cols-1 md:grid-cols-4 gap-2">
                    <div className="space-y-2">
                      <Label htmlFor="date" className="flex items-center gap-2">
                        <Calendar className="w-4 h-4" />
                        Date *
                      </Label>
                      <Input
                        id="date"
                        name="date"
                        type="date"
                        value={formData.date}
                        onChange={handleChange}
                        required
                        min={new Date().toISOString().split('T')[0]}
                      />
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="startTime" className="flex items-center gap-2">
                        <Clock className="w-4 h-4" />
                        Start Time *
                      </Label>
                      <Input
                        id="startTime"
                        name="startTime"
                        type="time"
                        value={formData.startTime}
                        onChange={handleChange}
                        required
                      />
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="endTime" className="flex items-center gap-2">
                        <Clock className="w-4 h-4" />
                        End Time *
                      </Label>
                      <Input
                        id="endTime"
                        name="endTime"
                        type="time"
                        value={formData.endTime}
                        onChange={handleChange}
                        required
                      />
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="guests" className="flex items-center gap-2">
                        <Users className="w-4 h-4" />
                        Guests *
                      </Label>
                      <Input
                        id="guests"
                        name="guests"
                        type="number"
                        min="1"
                        max="12"
                        value={formData.guests}
                        onChange={handleChange}
                        required
                        placeholder="2"
                      />
                    </div>
                  </div>

                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <Label className="text-base font-medium">Table Selection</Label>
                      <Button
                        type="button"
                        variant="outline"
                        size="sm"
                        onClick={checkAvailableTables}
                        disabled={isCheckingTables || !formData.date || !formData.startTime || !formData.endTime}
                      >
                        {isCheckingTables ? "Checking..." : "Check Available Tables"}
                      </Button>
                    </div>
                    
                    {showTableSelection && (
                      <div className="space-y-3">
                        <div className="grid grid-cols-2 gap-4">
                          <div className="space-y-2">
                            <Label htmlFor="tableNumber">Choose Table (Optional)</Label>
                            <select
                              id="tableNumber"
                              name="tableNumber"
                              value={formData.tableNumber}
                              onChange={handleChange}
                              className="w-full px-3 py-2 border border-input bg-background rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-ring focus:border-transparent"
                            >
                              <option value="">Select Table</option>
                              {availableTables.map(tableNum => (
                                <option key={tableNum} value={tableNum}>
                                  Table #{tableNum}
                                </option>
                              ))}
                            </select>
                          </div>
                          <div className="space-y-2">
                            <Label className="text-sm text-muted-foreground">Available Tables</Label>
                            <div className="text-sm p-2 bg-muted/50 rounded border">
                              {availableTables.length > 0 
                                ? `${availableTables.length} tables available: ${availableTables.slice(0, 5).join(', ')}${availableTables.length > 5 ? '...' : ''}` 
                                : "No tables available for this time slot"}
                            </div>
                          </div>
                        </div>
                      </div>
                    )}
                  </div>

                  <div className="flex items-start space-x-2">
                    <input
                      type="checkbox"
                      name="newsletter"
                      id="newsletter"
                      checked={formData.newsletter}
                      onChange={handleChange}
                      className="mt-1 w-4 h-4 text-primary border-gray-300 rounded focus:ring-primary"
                    />
                    <label htmlFor="newsletter" className="text-sm text-muted-foreground">
                      Sign up for our newsletter to receive special offers and updates
                    </label>
                  </div>

                  <Button
                    type="submit"
                    className="w-full gradient-elegant text-white border-0 hover:shadow-gold transition-smooth"
                    disabled={isSubmitting}
                    size="lg"
                  >
                    {isSubmitting ? "Reserving..." : "Confirm Reservation"}
                  </Button>
                </form>
              </CardContent>
            </Card>
            
            <div className="mt-8 p-6 bg-muted/50 rounded-lg">
              <h3 className="font-semibold mb-2">Reservation Policy</h3>
              <ul className="text-sm text-muted-foreground space-y-1">
                <li>• Reservations are held for 15 minutes past the scheduled time</li>
                <li>• Please call us at (202) 555-4567 to modify or cancel your reservation</li>
                <li>• For parties larger than 12, please contact us directly</li>
              </ul>
            </div>
          </TabsContent>
          
          <TabsContent value="view" className="space-y-6">
            {!isAuthenticated ? (
              <Card className="shadow-elegant">
                <CardHeader className="text-center">
                  <CardTitle>Login Required</CardTitle>
                  <CardDescription>
                    Please log in to view your reservations
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <LoginForm onLogin={handleLogin} />
                </CardContent>
              </Card>
            ) : (
              <div className="space-y-6">
                <div className="text-center">
                  <h2 className="text-3xl font-semibold mb-2">
                    {isAdmin ? 'All Reservations' : 'Your Reservations'}
                  </h2>
                  <p className="text-muted-foreground">
                    {isAdmin ? 'Manage all restaurant reservations' : 'View and manage your reservations'}
                  </p>
                </div>
                
                {reservations.length === 0 ? (
                  <Card className="shadow-elegant">
                    <CardContent className="text-center py-12">
                      <p className="text-muted-foreground">
                        {isAdmin ? 'No reservations found in the system.' : 'You have no reservations yet.'}
                      </p>
                    </CardContent>
                  </Card>
                ) : (
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-2 gap-6">
                    {reservations.map((r) => (
                      <Card key={r.reservation_id} className="shadow-elegant">
                        <CardHeader className="text-center bg-gradient-to-br from-primary/5 to-accent/5">
                          <CardTitle className="text-2xl">{r.customer_name}</CardTitle>
                        </CardHeader>
                        <CardContent className="text-center space-y-2 mt-2">
                          <p className="flex items-center justify-center gap-2">
                            <Calendar className="w-4 h-4 text-primary" />
                            {new Date(r.time_slot).toLocaleDateString()}
                          </p>
                          <p className="flex items-center justify-center gap-2">
                            <Clock className="w-4 h-4 text-primary" />
                            {new Date(r.time_slot).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                          </p>
                          <p className="flex items-center justify-center gap-2">
                            <Users className="w-4 h-4 text-primary" />
                            {r.number_of_guests} guest(s)
                          </p>
                          <p className="text-sm text-muted-foreground">Table #{r.table_number}</p>
                          {!isAdmin && canCancelReservation(r.time_slot) && (
                            <Button 
                              variant="destructive" 
                              size="sm" 
                              className="mt-2"
                              onClick={() => deleteReservation(r.reservation_id)}
                            >
                              Cancel Reservation
                            </Button>
                          )}
                          {!isAdmin && !canCancelReservation(r.time_slot) && (
                            <p className="text-xs text-muted-foreground mt-2">
                              Cancellation not available (less than 15 minutes to start time)
                            </p>
                          )}
                        </CardContent>
                      </Card>
                    ))}
                  </div>
                )}
              </div>
            )}
          </TabsContent>
        </Tabs>
      </div>
    </main>
  );
};

export default Reservations;