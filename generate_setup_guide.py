#!/usr/bin/env python3
"""
Generate a professional PDF setup guide for SmartMeet project
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, ListFlowable, ListItem
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib import colors
import datetime

def create_setup_guide():
    """Generate the PDF setup guide"""
    
    # Create PDF
    doc = SimpleDocTemplate(
        "steps_to_follow.pdf",
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72,
    )
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define custom styles
    styles = getSampleStyleSheet()
    
    # Title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=HexColor('#2563eb'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Heading styles
    h1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=HexColor('#1e40af'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    )
    
    h2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=HexColor('#3b82f6'),
        spaceAfter=10,
        spaceBefore=15,
        fontName='Helvetica-Bold'
    )
    
    # Body text style
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leading=14
    )
    
    # Code style
    code_style = ParagraphStyle(
        'Code',
        parent=styles['Code'],
        fontSize=9,
        fontName='Courier',
        textColor=HexColor('#1f2937'),
        backColor=HexColor('#f3f4f6'),
        borderPadding=8,
        leftIndent=20,
        spaceAfter=10
    )
    
    warning_style = ParagraphStyle(
        'Warning',
        parent=body_style,
        textColor=HexColor('#dc2626'),
        fontSize=10,
        leftIndent=20,
        rightIndent=20,
        spaceAfter=10
    )
    
    note_style = ParagraphStyle(
        'Note',
        parent=body_style,
        textColor=HexColor('#059669'),
        fontSize=10,
        leftIndent=20,
        rightIndent=20,
        spaceAfter=10
    )
    
    # Title
    elements.append(Paragraph("SmartMeet Setup Guide", title_style))
    elements.append(Paragraph("AI-Powered Meeting Summarizer", styles['Normal']))
    elements.append(Spacer(1, 0.3 * inch))
    
    # Introduction
    elements.append(Paragraph("📋 Introduction", h1_style))
    elements.append(Paragraph(
        "This guide will walk you through setting up the SmartMeet application on your local machine. "
        "Follow each step carefully to ensure a smooth installation process.",
        body_style
    ))
    elements.append(Spacer(1, 0.2 * inch))
    
    # Prerequisites
    elements.append(Paragraph("✅ Prerequisites", h1_style))
    elements.append(Paragraph("Before starting, ensure you have the following installed:", body_style))
    
    prereq_items = [
        "Python 3.8 or higher (Download from python.org)",
        "Node.js 16+ and npm (Download from nodejs.org)",
        "Git (Download from git-scm.com)",
        "At least 8GB RAM (16GB recommended for optimal performance)",
        "5GB free disk space (for AI models and dependencies)"
    ]
    
    for item in prereq_items:
        elements.append(Paragraph(f"• {item}", body_style))
    
    elements.append(Spacer(1, 0.2 * inch))
    
    # System Requirements
    elements.append(Paragraph("💻 System Requirements", h1_style))
    
    req_data = [
        ['Component', 'Minimum', 'Recommended'],
        ['RAM', '8GB', '16GB'],
        ['Storage', '5GB free', '10GB free'],
        ['CPU', 'Dual-core', 'Quad-core or better'],
        ['GPU', 'Not required', 'CUDA-capable (for faster processing)']
    ]
    
    req_table = Table(req_data, colWidths=[2*inch, 2*inch, 2*inch])
    req_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#3b82f6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f9fafb')),
        ('GRID', (0, 0), (-1, -1), 1, HexColor('#e5e7eb'))
    ]))
    elements.append(req_table)
    elements.append(Spacer(1, 0.3 * inch))
    
    # Page break
    elements.append(PageBreak())
    
    # Step-by-step setup
    elements.append(Paragraph("🚀 Step-by-Step Setup", h1_style))
    
    # Step 1: Clone Repository
    elements.append(Paragraph("Step 1: Clone the Repository", h2_style))
    elements.append(Paragraph("Open your terminal/command prompt and run:", body_style))
    elements.append(Paragraph("git clone [your-github-repo-url]<br/>cd SmartMeet", code_style))
    elements.append(Paragraph(
        "<b>Note:</b> Replace [your-github-repo-url] with your actual GitHub repository URL.",
        note_style
    ))
    elements.append(Spacer(1, 0.2 * inch))
    
    # Step 2: Backend Setup
    elements.append(Paragraph("Step 2: Backend Setup", h2_style))
    
    elements.append(Paragraph("2.1 Navigate to Backend Directory", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("cd backend", code_style))
    
    elements.append(Paragraph("2.2 Create Virtual Environment", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("python -m venv venv", code_style))
    
    elements.append(Paragraph("2.3 Activate Virtual Environment", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("<b>Windows:</b>", body_style))
    elements.append(Paragraph("venv\\Scripts\\activate", code_style))
    elements.append(Paragraph("<b>macOS/Linux:</b>", body_style))
    elements.append(Paragraph("source venv/bin/activate", code_style))
    
    elements.append(Paragraph("2.4 Install Python Dependencies", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("pip install -r requirements.txt", code_style))
    
    elements.append(Paragraph(
        "<b>⚠️ CRITICAL FIX:</b> After installing requirements, you MUST downgrade numpy for compatibility:",
        warning_style
    ))
    elements.append(Paragraph("pip uninstall -y numpy<br/>pip install numpy==1.24.3", code_style))
    elements.append(Paragraph(
        "<b>Why?</b> PyTorch 2.1.0 (required by Whisper) is incompatible with numpy 2.x. "
        "This fix prevents the 'RuntimeError: Numpy is not available' error.",
        note_style
    ))
    
    elements.append(Paragraph("2.5 Configure Environment (Optional)", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("Copy the example environment file:", body_style))
    elements.append(Paragraph("copy .env.example .env    # Windows<br/>cp .env.example .env      # macOS/Linux", code_style))
    elements.append(Paragraph("Edit the .env file if you need to change default settings (optional).", body_style))
    
    elements.append(Spacer(1, 0.2 * inch))
    
    # Page break
    elements.append(PageBreak())
    
    # Step 3: Frontend Setup
    elements.append(Paragraph("Step 3: Frontend Setup", h2_style))
    
    elements.append(Paragraph("3.1 Navigate to Frontend Directory", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("cd ../frontend", code_style))
    
    elements.append(Paragraph("3.2 Install Node Dependencies", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("npm install", code_style))
    elements.append(Paragraph(
        "<b>Note:</b> This may take 2-5 minutes depending on your internet connection.",
        note_style
    ))
    elements.append(Spacer(1, 0.3 * inch))
    
    # Step 4: Running the Application
    elements.append(Paragraph("Step 4: Running the Application", h2_style))
    elements.append(Paragraph(
        "You'll need TWO terminal windows open simultaneously - one for backend, one for frontend.",
        body_style
    ))
    
    elements.append(Paragraph("4.1 Start Backend Server (Terminal 1)", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("cd backend<br/>venv\\Scripts\\activate    # Windows<br/>python run_server.py", code_style))
    elements.append(Paragraph(
        "Wait for the message: <b>\"Application startup complete\"</b><br/>"
        "Backend will be running at: <b>http://localhost:8000</b>",
        note_style
    ))
    elements.append(Paragraph(
        "<b>First Run Note:</b> The first time you start the backend, it will download AI models "
        "(~500MB total). This is a one-time process and may take 5-10 minutes.",
        warning_style
    ))
    
    elements.append(Paragraph("4.2 Start Frontend Server (Terminal 2)", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("cd frontend<br/>npm run dev", code_style))
    elements.append(Paragraph(
        "Wait for the message showing: <b>Local: http://localhost:5173/</b>",
        note_style
    ))
    
    elements.append(Paragraph("4.3 Access the Application", ParagraphStyle('h3', parent=h2_style, fontSize=12)))
    elements.append(Paragraph("Open your web browser and navigate to:", body_style))
    elements.append(Paragraph("<b>http://localhost:5173</b>", code_style))
    
    elements.append(Spacer(1, 0.2 * inch))
    
    # Page break
    elements.append(PageBreak())
    
    # Usage Instructions
    elements.append(Paragraph("📖 Using SmartMeet", h1_style))
    
    usage_steps = [
        "Click <b>\"Get started free\"</b> to go to the upload page",
        "Drag and drop an audio file (MP3, WAV, M4A, OGG, FLAC, WebM, MP4) or click <b>\"Select File\"</b>",
        "Wait for processing (typically 30-60 seconds for a 10-minute meeting)",
        "View the transcript and summary in the results panel",
        "Click <b>\"TXT\"</b>, <b>\"Markdown\"</b>, or <b>\"PDF\"</b> to export your summary"
    ]
    
    for i, step in enumerate(usage_steps, 1):
        elements.append(Paragraph(f"{i}. {step}", body_style))
    
    elements.append(Spacer(1, 0.3 * inch))
    
    # Troubleshooting
    elements.append(Paragraph("🔧 Troubleshooting", h1_style))
    
    # Issue 1
    elements.append(Paragraph("Issue: \"RuntimeError: Numpy is not available\"", h2_style))
    elements.append(Paragraph("<b>Solution:</b> Install the correct numpy version:", body_style))
    elements.append(Paragraph("pip uninstall -y numpy<br/>pip install numpy==1.24.3", code_style))
    
    # Issue 2
    elements.append(Paragraph("Issue: Backend server exits immediately", h2_style))
    elements.append(Paragraph(
        "<b>Solution:</b> Use the provided run_server.py script instead of main.py:",
        body_style
    ))
    elements.append(Paragraph("python run_server.py", code_style))
    
    # Issue 3
    elements.append(Paragraph("Issue: CORS errors in browser console", h2_style))
    elements.append(Paragraph(
        "<b>Solution:</b> Ensure backend is running and check that .env file has correct CORS_ORIGINS setting.",
        body_style
    ))
    
    # Issue 4
    elements.append(Paragraph("Issue: Port already in use", h2_style))
    elements.append(Paragraph(
        "<b>Solution:</b> Check if another instance is running. On Windows, find and kill the process:",
        body_style
    ))
    elements.append(Paragraph(
        "netstat -ano | findstr :8000<br/>taskkill /PID [process_id] /F",
        code_style
    ))
    
    # Issue 5
    elements.append(Paragraph("Issue: Models downloading slowly", h2_style))
    elements.append(Paragraph(
        "<b>Solution:</b> This is normal for first run. Models are ~500MB total. "
        "Be patient and ensure stable internet connection.",
        body_style
    ))
    
    elements.append(Spacer(1, 0.3 * inch))
    
    # Page break
    elements.append(PageBreak())
    
    # Important Notes
    elements.append(Paragraph("📌 Important Notes", h1_style))
    
    notes = [
        "<b>GPU Acceleration:</b> If you have an NVIDIA GPU, install CUDA toolkit for faster processing. "
        "The application works fine on CPU but will be slower.",
        
        "<b>Model Selection:</b> Default Whisper model is 'base' (good balance of speed and accuracy). "
        "You can change this in .env file to 'tiny' (faster) or 'small'/'medium'/'large' (more accurate but slower).",
        
        "<b>File Size Limits:</b> Backend accepts files up to 100MB. For larger files, adjust MAX_FILE_SIZE in .env.",
        
        "<b>Processing Time:</b> A 10-minute meeting typically takes 30-60 seconds on CPU, "
        "10-20 seconds on GPU.",
        
        "<b>Empty Results:</b> If you get empty transcripts, ensure your audio file contains clear speech. "
        "Very short files (<10 seconds) may not produce meaningful results.",
        
        "<b>Keep Servers Running:</b> Both backend and frontend servers must stay running while using the application. "
        "Don't close the terminal windows!"
    ]
    
    for note in notes:
        elements.append(Paragraph(f"• {note}", body_style))
    
    elements.append(Spacer(1, 0.3 * inch))
    
    # Quick Reference
    elements.append(Paragraph("⚡ Quick Reference Commands", h1_style))
    
    elements.append(Paragraph("<b>Start Backend:</b>", h2_style))
    elements.append(Paragraph(
        "cd backend<br/>"
        "venv\\Scripts\\activate  # On Windows<br/>"
        "python run_server.py",
        code_style
    ))
    
    elements.append(Paragraph("<b>Start Frontend:</b>", h2_style))
    elements.append(Paragraph(
        "cd frontend<br/>"
        "npm run dev",
        code_style
    ))
    
    elements.append(Paragraph("<b>Access URLs:</b>", h2_style))
    ref_data = [
        ['Service', 'URL'],
        ['Frontend Application', 'http://localhost:5173'],
        ['Backend API', 'http://localhost:8000'],
        ['API Documentation', 'http://localhost:8000/docs']
    ]
    
    ref_table = Table(ref_data, colWidths=[2.5*inch, 3.5*inch])
    ref_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#3b82f6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f9fafb')),
        ('GRID', (0, 0), (-1, -1), 1, HexColor('#e5e7eb')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold')
    ]))
    elements.append(ref_table)
    
    elements.append(Spacer(1, 0.4 * inch))
    
    # Footer
    elements.append(Paragraph("🎉 You're All Set!", h1_style))
    elements.append(Paragraph(
        "If you encounter any issues not covered in this guide, check the project README.md "
        "or contact the project maintainer. Happy summarizing!",
        body_style
    ))
    
    elements.append(Spacer(1, 0.3 * inch))
    
    # Document info
    elements.append(Paragraph(
        f"<i>Document generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}<br/>"
        "SmartMeet v1.0.0</i>",
        ParagraphStyle('footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey, alignment=TA_CENTER)
    ))
    
    # Build PDF
    doc.build(elements)
    print("✅ PDF generated successfully: steps_to_follow.pdf")

if __name__ == "__main__":
    try:
        create_setup_guide()
    except Exception as e:
        print(f"❌ Error generating PDF: {e}")
        print("Make sure 'reportlab' is installed: pip install reportlab")
