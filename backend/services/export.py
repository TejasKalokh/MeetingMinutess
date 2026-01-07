from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import markdown
from datetime import datetime
from typing import Dict
import io


class ExportService:
    """Service for exporting meeting summaries in various formats"""
    
    def export_to_pdf(self, data: Dict, meeting_title: str = "Meeting Summary") -> bytes:
        """
        Export summary to PDF format
        
        Args:
            data: Dictionary containing transcript and summary
            meeting_title: Title of the meeting
            
        Returns:
            PDF file as bytes
        """
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=RGBColor(0, 51, 102),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=RGBColor(0, 102, 204),
            spaceAfter=12,
            spaceBefore=12
        )
        
        # Title
        story.append(Paragraph(meeting_title, title_style))
        story.append(Paragraph(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Summary
        story.append(Paragraph("Executive Summary", heading_style))
        story.append(Paragraph(data.get('summary', 'No summary available'), styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Key Points
        if data.get('key_points'):
            story.append(Paragraph("Key Points", heading_style))
            for point in data['key_points']:
                story.append(Paragraph(f"• {point}", styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
        
        # Action Items
        if data.get('action_items'):
            story.append(Paragraph("Action Items", heading_style))
            for item in data['action_items']:
                story.append(Paragraph(f"□ {item}", styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
        
        # Decisions
        if data.get('decisions'):
            story.append(Paragraph("Decisions Made", heading_style))
            for decision in data['decisions']:
                story.append(Paragraph(f"✓ {decision}", styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
        
        # Participants
        if data.get('participants'):
            story.append(Paragraph("Participants", heading_style))
            story.append(Paragraph(", ".join(data['participants']), styles['Normal']))
            story.append(Spacer(1, 0.3*inch))
        
        # Full Transcript
        story.append(PageBreak())
        story.append(Paragraph("Full Transcript", heading_style))
        story.append(Paragraph(data.get('transcript', 'No transcript available'), styles['Normal']))
        
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
    
    def export_to_docx(self, data: Dict, meeting_title: str = "Meeting Summary") -> bytes:
        """
        Export summary to DOCX format
        
        Args:
            data: Dictionary containing transcript and summary
            meeting_title: Title of the meeting
            
        Returns:
            DOCX file as bytes
        """
        doc = Document()
        
        # Title
        title = doc.add_heading(meeting_title, 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Date
        date_para = doc.add_paragraph(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        doc.add_paragraph()  # Spacing
        
        # Summary
        doc.add_heading('Executive Summary', 1)
        doc.add_paragraph(data.get('summary', 'No summary available'))
        
        # Key Points
        if data.get('key_points'):
            doc.add_heading('Key Points', 1)
            for point in data['key_points']:
                doc.add_paragraph(point, style='List Bullet')
        
        # Action Items
        if data.get('action_items'):
            doc.add_heading('Action Items', 1)
            for item in data['action_items']:
                doc.add_paragraph(item, style='List Bullet')
        
        # Decisions
        if data.get('decisions'):
            doc.add_heading('Decisions Made', 1)
            for decision in data['decisions']:
                doc.add_paragraph(decision, style='List Bullet')
        
        # Participants
        if data.get('participants'):
            doc.add_heading('Participants', 1)
            doc.add_paragraph(", ".join(data['participants']))
        
        # Full Transcript
        doc.add_page_break()
        doc.add_heading('Full Transcript', 1)
        doc.add_paragraph(data.get('transcript', 'No transcript available'))
        
        # Save to bytes
        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)
        return buffer.getvalue()
    
    def export_to_markdown(self, data: Dict, meeting_title: str = "Meeting Summary") -> str:
        """
        Export summary to Markdown format
        
        Args:
            data: Dictionary containing transcript and summary
            meeting_title: Title of the meeting
            
        Returns:
            Markdown formatted string
        """
        md_content = f"# {meeting_title}\n\n"
        md_content += f"*Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}*\n\n"
        md_content += "---\n\n"
        
        # Summary
        md_content += "## Executive Summary\n\n"
        md_content += f"{data.get('summary', 'No summary available')}\n\n"
        
        # Key Points
        if data.get('key_points'):
            md_content += "## Key Points\n\n"
            for point in data['key_points']:
                md_content += f"- {point}\n"
            md_content += "\n"
        
        # Action Items
        if data.get('action_items'):
            md_content += "## Action Items\n\n"
            for item in data['action_items']:
                md_content += f"- [ ] {item}\n"
            md_content += "\n"
        
        # Decisions
        if data.get('decisions'):
            md_content += "## Decisions Made\n\n"
            for decision in data['decisions']:
                md_content += f"- ✓ {decision}\n"
            md_content += "\n"
        
        # Participants
        if data.get('participants'):
            md_content += "## Participants\n\n"
            md_content += ", ".join(data['participants']) + "\n\n"
        
        # Full Transcript
        md_content += "---\n\n"
        md_content += "## Full Transcript\n\n"
        md_content += f"{data.get('transcript', 'No transcript available')}\n"
        
        return md_content
    
    def export_to_txt(self, data: Dict, meeting_title: str = "Meeting Summary") -> str:
        """
        Export summary to plain text format
        
        Args:
            data: Dictionary containing transcript and summary
            meeting_title: Title of the meeting
            
        Returns:
            Plain text formatted string
        """
        txt_content = f"{meeting_title}\n"
        txt_content += "=" * len(meeting_title) + "\n\n"
        txt_content += f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}\n\n"
        txt_content += "-" * 50 + "\n\n"
        
        # Summary
        txt_content += "EXECUTIVE SUMMARY\n\n"
        txt_content += f"{data.get('summary', 'No summary available')}\n\n"
        
        # Key Points
        if data.get('key_points'):
            txt_content += "KEY POINTS\n\n"
            for i, point in enumerate(data['key_points'], 1):
                txt_content += f"{i}. {point}\n"
            txt_content += "\n"
        
        # Action Items
        if data.get('action_items'):
            txt_content += "ACTION ITEMS\n\n"
            for i, item in enumerate(data['action_items'], 1):
                txt_content += f"{i}. {item}\n"
            txt_content += "\n"
        
        # Decisions
        if data.get('decisions'):
            txt_content += "DECISIONS MADE\n\n"
            for i, decision in enumerate(data['decisions'], 1):
                txt_content += f"{i}. {decision}\n"
            txt_content += "\n"
        
        # Participants
        if data.get('participants'):
            txt_content += "PARTICIPANTS\n\n"
            txt_content += ", ".join(data['participants']) + "\n\n"
        
        # Full Transcript
        txt_content += "-" * 50 + "\n\n"
        txt_content += "FULL TRANSCRIPT\n\n"
        txt_content += f"{data.get('transcript', 'No transcript available')}\n"
        
        return txt_content
