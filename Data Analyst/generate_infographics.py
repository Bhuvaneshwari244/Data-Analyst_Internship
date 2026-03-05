import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, FancyArrowPatch
import numpy as np

# Create infographics directory
import os
if not os.path.exists('infographics'):
    os.makedirs('infographics')

# Infographic 1: Red Flags Checklist
def create_red_flags_infographic():
    fig, ax = plt.subplots(figsize=(12, 14))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 16)
    ax.axis('off')
    
    # Title
    title_box = FancyBboxPatch((0.5, 14.5), 9, 1.2, boxstyle="round,pad=0.1", 
                               edgecolor='black', facecolor='#E74C3C', linewidth=3)
    ax.add_patch(title_box)
    ax.text(5, 15.1, '🚩 INTERNSHIP SCAM RED FLAGS 🚩', 
            ha='center', va='center', fontsize=22, fontweight='bold', color='white')
    
    red_flags = [
        ('💰 PAYMENT REQUIRED', 'Any request for money before joining\n(Registration, Training, Equipment fees)', '#FF6B6B'),
        ('⚡ TOO GOOD TO BE TRUE', 'Extremely high stipends (₹50,000+)\nImmediate selection without interview', '#FF8C42'),
        ('📧 COMMUNICATION ISSUES', 'Gmail/Yahoo emails (not company domain)\nOnly WhatsApp/Telegram contact', '#FFA07A'),
        ('🔍 VERIFICATION PROBLEMS', 'No physical office or phone number\nCompany not found on Google Maps', '#FFB6C1'),
        ('📄 DOCUMENT RED FLAGS', 'Offer letters with spelling errors\nFake certificates, no proper contract', '#DDA0DD'),
        ('⏰ PRESSURE TACTICS', '"Offer expires in 24 hours"\nUrgent payment demands', '#98D8C8'),
        ('🏢 COMPANY ISSUES', 'Newly created website/LinkedIn profiles\nNo employee reviews on Glassdoor', '#87CEEB'),
        ('🎯 UNREALISTIC PROMISES', 'Guaranteed job after internship\n"Work 2 hours, earn ₹10,000"', '#F0E68C'),
    ]
    
    y_pos = 13
    for i, (title, desc, color) in enumerate(red_flags):
        # Box
        box = FancyBboxPatch((0.8, y_pos - 0.9), 8.4, 1.3, boxstyle="round,pad=0.05", 
                            edgecolor='black', facecolor=color, linewidth=2)
        ax.add_patch(box)
        
        # Text
        ax.text(1.2, y_pos - 0.25, title, fontsize=13, fontweight='bold', va='center')
        ax.text(1.2, y_pos - 0.65, desc, fontsize=10, va='center', style='italic')
        
        y_pos -= 1.5
    
    # Bottom warning
    warning_box = FancyBboxPatch((0.5, 0.3), 9, 0.8, boxstyle="round,pad=0.05", 
                                 edgecolor='black', facecolor='#FFD700', linewidth=3)
    ax.add_patch(warning_box)
    ax.text(5, 0.7, '⚠️ IF YOU SEE 2+ RED FLAGS, DO NOT PROCEED! ⚠️', 
            ha='center', va='center', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('infographics/infographic1_red_flags.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Infographic 1 created: Red Flags Checklist")
    plt.close()

# Infographic 2: Verification Process Flowchart
def create_verification_flowchart():
    fig, ax = plt.subplots(figsize=(12, 14))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 15)
    ax.axis('off')
    
    # Title
    title_box = FancyBboxPatch((0.5, 13.5), 9, 1, boxstyle="round,pad=0.1", 
                               edgecolor='black', facecolor='#3498DB', linewidth=3)
    ax.add_patch(title_box)
    ax.text(5, 14, '✓ INTERNSHIP VERIFICATION PROCESS', 
            ha='center', va='center', fontsize=20, fontweight='bold', color='white')
    
    steps = [
        ('STEP 1: RESEARCH', 'Check company website\nSearch on Google Maps\nRead reviews on Glassdoor', '#2ECC71'),
        ('STEP 2: VERIFY DOMAIN', 'Official company email?\nNot Gmail/Yahoo/Outlook', '#3498DB'),
        ('STEP 3: CHECK REGISTRATION', 'MCA website verification\nGST number check\nCompany age > 1 year', '#9B59B6'),
        ('STEP 4: INTERVIEW PROCESS', 'Video call interview\nMeet multiple team members\nAsk specific questions', '#E67E22'),
        ('STEP 5: OFFER VERIFICATION', 'Call official company number\nVerify with HR department\nCheck offer letter details', '#E74C3C'),
        ('STEP 6: PAYMENT CHECK', 'NO payment required?\nIf YES = SCAM!\nIf NO = Proceed', '#C0392B'),
        ('STEP 7: FINAL CHECKS', 'Proper internship agreement\nClear responsibilities\nOfficial start date', '#16A085'),
    ]
    
    y_pos = 12.5
    for i, (title, desc, color) in enumerate(steps):
        # Step box
        box = FancyBboxPatch((1, y_pos - 0.8), 8, 1.2, boxstyle="round,pad=0.08", 
                            edgecolor='black', facecolor=color, linewidth=2.5)
        ax.add_patch(box)
        
        # Step number circle
        circle = Circle((1.5, y_pos - 0.2), 0.3, facecolor='white', edgecolor='black', linewidth=2)
        ax.add_patch(circle)
        ax.text(1.5, y_pos - 0.2, str(i+1), ha='center', va='center', 
                fontsize=14, fontweight='bold')
        
        # Text
        ax.text(2.2, y_pos - 0.1, title, fontsize=12, fontweight='bold', va='center', color='white')
        ax.text(2.2, y_pos - 0.5, desc, fontsize=9, va='center', color='white')
        
        # Arrow to next step
        if i < len(steps) - 1:
            arrow = FancyArrowPatch((5, y_pos - 0.9), (5, y_pos - 1.5),
                                   arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
            ax.add_patch(arrow)
        
        y_pos -= 1.7
    
    # Final decision box
    decision_box = FancyBboxPatch((0.5, 0.5), 9, 0.9, boxstyle="round,pad=0.08", 
                                  edgecolor='black', facecolor='#27AE60', linewidth=3)
    ax.add_patch(decision_box)
    ax.text(5, 0.95, '✓ ALL CHECKS PASSED? SAFE TO PROCEED!', 
            ha='center', va='center', fontsize=16, fontweight='bold', color='white')
    
    plt.tight_layout()
    plt.savefig('infographics/infographic2_verification_process.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Infographic 2 created: Verification Process Flowchart")
    plt.close()

# Infographic 3: Scam Pattern Timeline
def create_scam_timeline():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Title
    title_box = FancyBboxPatch((0.5, 8.5), 13, 1, boxstyle="round,pad=0.1", 
                               edgecolor='black', facecolor='#E74C3C', linewidth=3)
    ax.add_patch(title_box)
    ax.text(7, 9, '⏱️ TYPICAL INTERNSHIP SCAM TIMELINE', 
            ha='center', va='center', fontsize=22, fontweight='bold', color='white')
    
    # Timeline
    timeline_events = [
        ('DAY 1-2', 'Job Posting', 'Fake internship posted on\nWhatsApp/LinkedIn/Website', '#3498DB', 1),
        ('DAY 3-5', 'Application', 'Student applies\nReceives immediate response', '#9B59B6', 3.5),
        ('DAY 6-7', 'Fake Interview', 'Quick phone/video call\nNo technical questions', '#E67E22', 6),
        ('DAY 8-10', 'Selection', 'Congratulations email\nOffer letter sent', '#F39C12', 8.5),
        ('DAY 11-15', 'Payment Request', '💰 Fee demanded\n(Registration/Training)', '#E74C3C', 11),
        ('DAY 16-20', 'Victim Pays', 'Student makes payment\nReceives fake documents', '#C0392B', 1),
        ('DAY 21-30', 'Excuses Begin', 'Delayed start dates\nVague responses', '#D35400', 3.5),
        ('DAY 31-60', 'Communication Stops', 'No response to messages\nNumbers blocked', '#7F8C8D', 6),
        ('DAY 61+', 'Scam Realized', 'Student realizes fraud\nFiles complaint (often too late)', '#2C3E50', 8.5),
    ]
    
    # Draw timeline line
    ax.plot([1, 11], [7, 7], 'k-', linewidth=4)
    ax.plot([1, 11], [3.5, 3.5], 'k-', linewidth=4)
    
    for i, (day, title, desc, color, x_pos) in enumerate(timeline_events):
        if i < 5:  # Top row
            y_base = 7
            y_box = 7.3
            y_text = 7.5
        else:  # Bottom row
            y_base = 3.5
            y_box = 1.5
            y_text = 1.7
        
        # Event marker
        circle = Circle((x_pos, y_base), 0.15, facecolor=color, edgecolor='black', linewidth=2)
        ax.add_patch(circle)
        
        # Event box
        box = FancyBboxPatch((x_pos - 0.9, y_box), 1.8, 1.5, boxstyle="round,pad=0.05", 
                            edgecolor='black', facecolor=color, linewidth=2, alpha=0.8)
        ax.add_patch(box)
        
        # Text
        ax.text(x_pos, y_text + 1.1, day, ha='center', va='center', 
                fontsize=9, fontweight='bold', color='white')
        ax.text(x_pos, y_text + 0.7, title, ha='center', va='center', 
                fontsize=10, fontweight='bold', color='white')
        ax.text(x_pos, y_text + 0.2, desc, ha='center', va='center', 
                fontsize=7, color='white')
    
    # Warning box
    warning_box = FancyBboxPatch((0.5, 0.2), 13, 0.7, boxstyle="round,pad=0.05", 
                                 edgecolor='black', facecolor='#FFD700', linewidth=3)
    ax.add_patch(warning_box)
    ax.text(7, 0.55, '⚠️ AVERAGE TIME TO REALIZE SCAM: 45-60 DAYS | AVERAGE LOSS: ₹11,500', 
            ha='center', va='center', fontsize=13, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('infographics/infographic3_scam_timeline.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Infographic 3 created: Scam Pattern Timeline")
    plt.close()

# Infographic 4: What To Do If Scammed
def create_recovery_process():
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    # Title
    title_box = FancyBboxPatch((0.5, 10.5), 9, 1, boxstyle="round,pad=0.1", 
                               edgecolor='black', facecolor='#E74C3C', linewidth=3)
    ax.add_patch(title_box)
    ax.text(5, 11, '🚨 WHAT TO DO IF YOU\'VE BEEN SCAMMED', 
            ha='center', va='center', fontsize=19, fontweight='bold', color='white')
    
    # Immediate actions
    immediate_box = FancyBboxPatch((0.8, 8.5), 8.4, 1.5, boxstyle="round,pad=0.08", 
                                   edgecolor='black', facecolor='#C0392B', linewidth=2.5)
    ax.add_patch(immediate_box)
    ax.text(5, 9.6, '⚡ IMMEDIATE ACTIONS (Within 24 Hours)', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='white')
    ax.text(5, 9.1, '1. Stop all communication with scammers\n2. Block numbers and report accounts\n3. Call your bank to freeze transactions', 
            ha='center', va='center', fontsize=10, color='white')
    
    # Evidence collection
    evidence_box = FancyBboxPatch((0.8, 6.8), 8.4, 1.3, boxstyle="round,pad=0.08", 
                                  edgecolor='black', facecolor='#E67E22', linewidth=2.5)
    ax.add_patch(evidence_box)
    ax.text(5, 7.8, '📸 COLLECT EVIDENCE', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='white')
    ax.text(5, 7.3, 'Screenshots of chats • Payment receipts • Offer letters\nWebsite screenshots • Email communications', 
            ha='center', va='center', fontsize=10, color='white')
    
    # File complaints
    complaint_box = FancyBboxPatch((0.8, 5.1), 8.4, 1.3, boxstyle="round,pad=0.08", 
                                   edgecolor='black', facecolor='#F39C12', linewidth=2.5)
    ax.add_patch(complaint_box)
    ax.text(5, 6.1, '📝 FILE COMPLAINTS', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='white')
    ax.text(5, 5.6, 'cybercrime.gov.in • Local police cyber cell\nYour college placement office • Platform where scam occurred', 
            ha='center', va='center', fontsize=10, color='white')
    
    # Financial recovery
    financial_box = FancyBboxPatch((0.8, 3.4), 8.4, 1.3, boxstyle="round,pad=0.08", 
                                   edgecolor='black', facecolor='#9B59B6', linewidth=2.5)
    ax.add_patch(financial_box)
    ax.text(5, 4.4, '💳 ATTEMPT FINANCIAL RECOVERY', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='white')
    ax.text(5, 3.9, 'Contact bank immediately • File chargeback (if credit card)\nProvide evidence to bank • Follow up regularly', 
            ha='center', va='center', fontsize=10, color='white')
    
    # Warn others
    warn_box = FancyBboxPatch((0.8, 1.7), 8.4, 1.3, boxstyle="round,pad=0.08", 
                              edgecolor='black', facecolor='#3498DB', linewidth=2.5)
    ax.add_patch(warn_box)
    ax.text(5, 2.7, '📢 WARN OTHERS', 
            ha='center', va='center', fontsize=14, fontweight='bold', color='white')
    ax.text(5, 2.2, 'Share on social media • Inform classmates\nPost on consumer forums • Help prevent others from falling victim', 
            ha='center', va='center', fontsize=10, color='white')
    
    # Bottom note
    note_box = FancyBboxPatch((0.5, 0.3), 9, 0.9, boxstyle="round,pad=0.05", 
                              edgecolor='black', facecolor='#27AE60', linewidth=3)
    ax.add_patch(note_box)
    ax.text(5, 0.75, '💚 DON\'T BE ASHAMED - You\'re not alone. Report and help others!', 
            ha='center', va='center', fontsize=13, fontweight='bold', color='white')
    
    plt.tight_layout()
    plt.savefig('infographics/infographic4_recovery_process.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Infographic 4 created: Recovery Process")
    plt.close()

# Infographic 5: Prevention Pyramid
def create_prevention_pyramid():
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 11)
    ax.axis('off')
    
    # Title
    title_box = FancyBboxPatch((0.5, 9.5), 9, 0.9, boxstyle="round,pad=0.1", 
                               edgecolor='black', facecolor='#2ECC71', linewidth=3)
    ax.add_patch(title_box)
    ax.text(5, 9.95, '🛡️ INTERNSHIP SCAM PREVENTION PYRAMID', 
            ha='center', va='center', fontsize=20, fontweight='bold', color='white')
    
    # Pyramid layers
    layers = [
        ('NEVER PAY MONEY', 'Golden Rule: Legitimate companies don\'t charge candidates', '#E74C3C', 8, 4, 0.6),
        ('VERIFY EVERYTHING', 'Company registration • Office address • Email domain', '#E67E22', 7.2, 5, 1),
        ('USE TRUSTED PLATFORMS', 'Official company websites • Verified job portals', '#F39C12', 6.2, 6, 1.3),
        ('ASK QUESTIONS', 'Company details • Current employees • Office visit', '#3498DB', 5, 7, 1.6),
        ('RESEARCH & REVIEWS', 'Google search • Glassdoor • Social media presence', '#9B59B6', 3.6, 8, 1.9),
        ('STAY INFORMED', 'Follow scam alerts • College notices • Cyber awareness', '#16A085', 2, 9, 2.2),
    ]
    
    for title, desc, color, y_pos, width, height in layers:
        # Trapezoid (pyramid layer)
        x_center = 5
        x_left = x_center - width/2
        x_right = x_center + width/2
        
        # Create polygon for trapezoid
        points = np.array([
            [x_left, y_pos],
            [x_right, y_pos],
            [x_right - 0.4, y_pos - height],
            [x_left + 0.4, y_pos - height]
        ])
        
        polygon = plt.Polygon(points, facecolor=color, edgecolor='black', linewidth=2.5)
        ax.add_patch(polygon)
        
        # Text
        ax.text(x_center, y_pos - height/2 + 0.15, title, 
                ha='center', va='center', fontsize=12, fontweight='bold', color='white')
        ax.text(x_center, y_pos - height/2 - 0.25, desc, 
                ha='center', va='center', fontsize=8, color='white')
    
    # Base message
    base_box = FancyBboxPatch((0.5, 0.3), 9, 0.8, boxstyle="round,pad=0.05", 
                              edgecolor='black', facecolor='#FFD700', linewidth=3)
    ax.add_patch(base_box)
    ax.text(5, 0.7, '⚠️ EACH LAYER ADDS PROTECTION - USE ALL LEVELS!', 
            ha='center', va='center', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('infographics/infographic5_prevention_pyramid.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Infographic 5 created: Prevention Pyramid")
    plt.close()

# Generate all infographics
if __name__ == "__main__":
    print("\n" + "="*60)
    print("GENERATING INTERNSHIP SCAM INFOGRAPHICS")
    print("="*60 + "\n")
    
    create_red_flags_infographic()
    create_verification_flowchart()
    create_scam_timeline()
    create_recovery_process()
    create_prevention_pyramid()
    
    print("\n" + "="*60)
    print("✓ ALL 5 INFOGRAPHICS GENERATED SUCCESSFULLY!")
    print("✓ Infographics saved in 'infographics/' folder")
    print("="*60 + "\n")
