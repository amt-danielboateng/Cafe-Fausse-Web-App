def get_reservation_confirmation_email(customer_name, reservation_details, reservation_date, reservation_time):
    """Generate HTML email template for reservation confirmation"""
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ font-family: 'Arial', sans-serif; line-height: 1.6; color: #333; margin: 0; padding: 0; }}
            .container {{ max-width: 600px; margin: 0 auto; background: #ffffff; }}
            .header {{ 
                background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); 
                color: white; 
                padding: 40px 30px; 
                text-align: center; 
                border-radius: 10px 10px 0 0; 
            }}
            .header h1 {{ margin: 0; font-size: 32px; }}
            .header h2 {{ margin: 10px 0 0 0; font-size: 24px; font-weight: 300; }}
            .content {{ padding: 30px; background: #f9fafb; }}
            .greeting {{ font-size: 18px; color: #374151; margin-bottom: 20px; }}
            .details {{ 
                background: white; 
                padding: 25px; 
                border-radius: 8px; 
                margin: 20px 0; 
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            .detail-row {{ 
                display: flex; 
                justify-content: space-between; 
                padding: 12px 0; 
                border-bottom: 1px solid #e5e7eb; 
            }}
            .detail-row:last-child {{ border-bottom: none; }}
            .detail-label {{ font-weight: 600; color: #6b7280; }}
            .detail-value {{ color: #111827; font-weight: 500; }}
            .table-highlight {{ 
                color: #f59e0b; 
                font-weight: bold; 
                font-size: 20px; 
            }}
            .info-section {{ 
                background: #fef3c7; 
                padding: 20px; 
                border-radius: 8px; 
                margin: 20px 0; 
                border-left: 4px solid #f59e0b;
            }}
            .info-section h3 {{ margin-top: 0; color: #92400e; }}
            .info-section ul {{ margin: 10px 0; padding-left: 20px; }}
            .info-section li {{ color: #78350f; margin: 8px 0; }}
            .footer {{ 
                background: #374151; 
                color: #d1d5db; 
                padding: 25px; 
                text-align: center; 
                border-radius: 0 0 10px 10px; 
                font-size: 14px; 
            }}
            .footer a {{ color: #f59e0b; text-decoration: none; }}
            .signature {{ margin-top: 20px; color: #4b5563; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🍽️ Café Fausse</h1>
                <h2>Reservation Confirmed!</h2>
            </div>
            
            <div class="content">
                <p class="greeting">Dear {customer_name},</p>
                
                <p>Thank you for choosing Café Fausse! We're delighted to confirm your reservation and look forward to serving you.</p>
                
                <div class="details">
                    <div class="detail-row">
                        <span class="detail-label">Reservation ID:</span>
                        <span class="detail-value">#{reservation_details['reservation_id']}</span>
                    </div>
                    <div class="detail-row">
                        <span class="detail-label">Date:</span>
                        <span class="detail-value">{reservation_date}</span>
                    </div>
                    <div class="detail-row">
                        <span class="detail-label">Time:</span>
                        <span class="detail-value">{reservation_time}</span>
                    </div>
                    <div class="detail-row">
                        <span class="detail-label">Table Number:</span>
                        <span class="table-highlight">Table #{reservation_details['table_number']}</span>
                    </div>
                    <div class="detail-row">
                        <span class="detail-label">Number of Guests:</span>
                        <span class="detail-value">{reservation_details['guests']}</span>
                    </div>
                </div>
                
                <div class="info-section">
                    <h3>📋 Important Information</h3>
                    <ul>
                        <li>Please arrive on time. Reservations are held for 15 minutes past the scheduled time.</li>
                        <li>To modify or cancel your reservation, please call us at <strong>(202) 555-4567</strong></li>
                        <li>For any questions, feel free to contact us at any time.</li>
                    </ul>
                </div>
                
                <p>We're excited to welcome you to Café Fausse and provide you with an unforgettable dining experience!</p>
                
                <p class="signature">
                    Warm regards,<br>
                    <strong>The Café Fausse Team</strong>
                </p>
            </div>
            
            <div class="footer">
                <p><strong>Café Fausse</strong></p>
                <p>1234 Culinary Ave | (202) 555-4567</p>
                <p><a href="mailto:reservations@cafefausse.com">reservations@cafefausse.com</a> | <a href="http://www.cafefausse.com">www.cafefausse.com</a></p>
                <p style="margin-top: 15px; font-size: 12px;">This is an automated confirmation email. Please do not reply directly to this message.</p>
            </div>
        </div>
    </body>
    </html>
    """

def get_newsletter_welcome_email(subscriber_name=None):
    """Generate HTML email template for newsletter welcome"""
    name_greeting = f"Dear {subscriber_name}" if subscriber_name else "Hello"
    
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ font-family: 'Arial', sans-serif; line-height: 1.6; color: #333; margin: 0; padding: 0; }}
            .container {{ max-width: 600px; margin: 0 auto; background: #ffffff; }}
            .header {{ 
                background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%); 
                color: white; 
                padding: 40px 30px; 
                text-align: center; 
                border-radius: 10px 10px 0 0; 
            }}
            .header h1 {{ margin: 0; font-size: 32px; }}
            .header h2 {{ margin: 10px 0 0 0; font-size: 20px; font-weight: 300; }}
            .content {{ padding: 40px 30px; background: #f9fafb; }}
            .welcome-text {{ font-size: 18px; color: #374151; margin-bottom: 25px; line-height: 1.8; }}
            .benefits {{ 
                background: white; 
                padding: 25px; 
                border-radius: 8px; 
                margin: 25px 0; 
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            .benefits h3 {{ color: #f59e0b; margin-top: 0; }}
            .benefit-item {{ 
                padding: 12px 0; 
                border-bottom: 1px solid #e5e7eb;
                display: flex;
                align-items: start;
            }}
            .benefit-item:last-child {{ border-bottom: none; }}
            .benefit-icon {{ 
                color: #f59e0b; 
                font-size: 20px; 
                margin-right: 12px; 
                font-weight: bold;
            }}
            .cta-box {{ 
                background: #fef3c7; 
                padding: 25px; 
                border-radius: 8px; 
                text-align: center; 
                margin: 25px 0; 
                border-left: 4px solid #f59e0b;
            }}
            .cta-button {{ 
                display: inline-block;
                background: #f59e0b; 
                color: white; 
                padding: 14px 30px; 
                text-decoration: none; 
                border-radius: 6px; 
                font-weight: bold;
                margin-top: 15px;
            }}
            .footer {{ 
                background: #374151; 
                color: #d1d5db; 
                padding: 25px; 
                text-align: center; 
                border-radius: 0 0 10px 10px; 
                font-size: 14px; 
            }}
            .footer a {{ color: #f59e0b; text-decoration: none; }}
            .social-links {{ margin: 15px 0; }}
            .social-links a {{ 
                display: inline-block; 
                margin: 0 10px; 
                color: #f59e0b; 
                text-decoration: none; 
                font-weight: bold;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🍽️ Café Fausse</h1>
                <h2>Welcome to Our Community!</h2>
            </div>
            
            <div class="content">
                <p class="welcome-text">{name_greeting},</p>
                
                <p class="welcome-text">
                    Thank you for subscribing to the Café Fausse newsletter! We're thrilled to have you join our community of food enthusiasts and culinary adventurers.
                </p>
                
                <div class="benefits">
                    <h3>🎁 As a Subscriber, You'll Receive:</h3>
                    <div class="benefit-item">
                        <span class="benefit-icon">✨</span>
                        <span><strong>Exclusive Offers:</strong> Special discounts and promotions available only to our subscribers</span>
                    </div>
                    <div class="benefit-item">
                        <span class="benefit-icon">🗓️</span>
                        <span><strong>Event Invitations:</strong> Early access to special events, wine tastings, and chef's table experiences</span>
                    </div>
                    <div class="benefit-item">
                        <span class="benefit-icon">📰</span>
                        <span><strong>Menu Updates:</strong> Be the first to know about new seasonal dishes and special menus</span>
                    </div>
                    <div class="benefit-item">
                        <span class="benefit-icon">👨🍳</span>
                        <span><strong>Behind the Scenes:</strong> Chef's stories, recipes, and culinary insights</span>
                    </div>
                    <div class="benefit-item">
                        <span class="benefit-icon">🎂</span>
                        <span><strong>Birthday Treats:</strong> A special surprise on your birthday</span>
                    </div>
                </div>
                
                <div class="cta-box">
                    <p style="margin: 0 0 10px 0; color: #78350f; font-size: 16px;">
                        <strong>Ready to experience Café Fausse?</strong>
                    </p>
                    <p style="margin: 0 0 15px 0; color: #92400e;">
                        Book your table now and enjoy our culinary excellence
                    </p>
                    <a href="https://cafe-fausse-web-app-3mc2.vercel.app/reservations" class="cta-button">Make a Reservation</a>
                </div>
                
                <p class="welcome-text">
                    We can't wait to serve you and share our passion for exceptional cuisine with you!
                </p>
                
                <p style="margin-top: 30px; color: #4b5563;">
                    Warm regards,<br>
                    <strong>The Café Fausse Team</strong>
                </p>
            </div>
            
            <div class="footer">
                <p><strong>Café Fausse</strong></p>
                <p>1234 Culinary Ave, Suite 100, Washington, DC 20002</p>
                <p>(202) 555-4567 | <a href="mailto:info@cafefausse.com">info@cafefausse.com</a></p>
                
                <div class="social-links">
                    <a href="#">Facebook</a> | 
                    <a href="#">Instagram</a> | 
                    <a href="#">Twitter</a>
                </div>
                
                <p style="margin-top: 15px; font-size: 12px; color: #9ca3af;">
                    You're receiving this email because you subscribed to our newsletter.<br>
                    <a href="#" style="color: #9ca3af;">Unsubscribe</a> | <a href="#" style="color: #9ca3af;">Update Preferences</a>
                </p>
            </div>
        </div>
    </body>
    </html>
    """