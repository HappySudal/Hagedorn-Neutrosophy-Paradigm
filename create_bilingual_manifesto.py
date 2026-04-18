#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
한영 혼합 선언문 생성 스크립트
Bilingual Manifesto Generator

실행 방법 | How to run:
python create_bilingual_manifesto.py "Z:\99_Develop\PJT_GitHub\20260418(01)_Hagedorn-Neutrosophy Paradigm"
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import sys
import os

def create_bilingual_manifesto(output_path):
    """한영 혼합 선언문 Word 문서 생성"""

    doc = Document()

    # 여백 설정
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # 제목
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.add_run("Hagendoborn-Neutrosophy Paradigm")
    title_run.font.size = Pt(28)
    title_run.font.bold = True
    title_run.font.color.rgb = RGBColor(31, 78, 120)

    # 제목 (한국어)
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.add_run("하게도른-뉴트로소피 패러다임")
    subtitle_run.font.size = Pt(24)
    subtitle_run.font.bold = True
    subtitle_run.font.color.rgb = RGBColor(46, 92, 138)

    # 주제 (영문)
    theme_en = doc.add_paragraph()
    theme_en.alignment = WD_ALIGN_PARAGRAPH.CENTER
    theme_en_run = theme_en.add_run("The End of Time-Based Induction in the Age of AI Coexistence")
    theme_en_run.font.size = Pt(12)
    theme_en_run.font.italic = True

    # 주제 (한국어)
    theme_ko = doc.add_paragraph()
    theme_ko.alignment = WD_ALIGN_PARAGRAPH.CENTER
    theme_ko_run = theme_ko.add_run("AI와 공존해야 하는 시대에서는 \"시간 기반 귀납(지식, 경험 등)\"으로는 더이상 세상을 이끌 수 없다.")
    theme_ko_run.font.size = Pt(12)
    theme_ko_run.font.italic = True

    # ===== 섹션 I: 개요 =====
    heading1 = doc.add_paragraph()
    heading1_run = heading1.add_run("I. Executive Summary | I. 개요")
    heading1_run.font.size = Pt(14)
    heading1_run.font.bold = True
    heading1_run.font.color.rgb = RGBColor(31, 78, 120)

    p1 = doc.add_paragraph("In an era where artificial intelligence coexists with humanity, time-based induction—knowledge and experience accumulated over years—can no longer serve as the guiding force for our world. This manifesto proposes a paradigm shift from traditional inductive reasoning to a new framework of understanding and action.")
    p1.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph("AI와 인류가 공존하는 시대에서, 오랜 시간에 걸쳐 축적된 지식과 경험인 시간 기반 귀납법은 더 이상 세상을 이끌 수 있는 힘이 될 수 없습니다. 본 선언문은 기존의 귀납적 추론에서 벗어나 새로운 이해와 행동의 패러다임으로의 전환을 제안합니다.")
    p2.paragraph_format.space_after = Pt(12)

    # ===== 섹션 II: 배경 =====
    heading2 = doc.add_paragraph()
    heading2_run = heading2.add_run("II. Background | II. 배경")
    heading2_run.font.size = Pt(14)
    heading2_run.font.bold = True
    heading2_run.font.color.rgb = RGBColor(31, 78, 120)

    subhead1 = doc.add_paragraph()
    subhead1_run = subhead1.add_run("1. The Rise of Artificial Intelligence | 1. 인공지능의 부상")
    subhead1_run.font.size = Pt(12)
    subhead1_run.font.bold = True
    subhead1_run.font.color.rgb = RGBColor(46, 92, 138)

    p3 = doc.add_paragraph("Artificial intelligence has evolved from a theoretical concept to a practical reality that permeates every aspect of our society. AI systems now process information at scales and speeds that far exceed human capability, challenging the traditional paradigm of knowledge accumulation through experience.")
    p3.paragraph_format.space_after = Pt(6)

    p4 = doc.add_paragraph("인공지능은 이론적 개념에서 벗어나 우리 사회의 모든 영역에 침투하는 실질적 현실로 진화했습니다. AI 시스템은 인간의 능력을 훨씬 초월하는 규모와 속도로 정보를 처리하며, 경험을 통한 지식 축적의 전통적 패러다임에 도전합니다.")
    p4.paragraph_format.space_after = Pt(12)

    subhead2 = doc.add_paragraph()
    subhead2_run = subhead2.add_run("2. The Limitations of Time-Based Induction | 2. 시간 기반 귀납법의 한계")
    subhead2_run.font.size = Pt(12)
    subhead2_run.font.bold = True
    subhead2_run.font.color.rgb = RGBColor(46, 92, 138)

    p5 = doc.add_paragraph("Time-based induction relies on the principle that knowledge accumulated through years of experience can predict future outcomes. However, this approach faces critical limitations:")
    p5.paragraph_format.space_after = Pt(6)

    doc.add_paragraph("Slow adaptation to rapid change", style='List Bullet')
    doc.add_paragraph("Bias from accumulated perspectives", style='List Bullet')
    doc.add_paragraph("Inability to process unprecedented data scales", style='List Bullet')

    p6 = doc.add_paragraph("시간 기반 귀납법은 수년간의 경험을 통해 축적된 지식이 미래의 결과를 예측할 수 있다는 원칙에 의존합니다. 하지만 이 접근 방식은 심각한 한계에 직면합니다:")
    p6.paragraph_format.space_after = Pt(6)

    doc.add_paragraph("급속한 변화에 대한 느린 적응력", style='List Bullet')
    doc.add_paragraph("축적된 관점으로부터의 편향", style='List Bullet')
    doc.add_paragraph("전례 없는 규모의 데이터 처리 불가능", style='List Bullet')

    # ===== 섹션 III: 핵심 논점 =====
    heading3 = doc.add_paragraph()
    heading3_run = heading3.add_run("III. Core Arguments | III. 핵심 논점")
    heading3_run.font.size = Pt(14)
    heading3_run.font.bold = True
    heading3_run.font.color.rgb = RGBColor(31, 78, 120)

    subhead3 = doc.add_paragraph()
    subhead3_run = subhead3.add_run("1. Beyond Induction: The Need for New Paradigms")
    subhead3_run.font.size = Pt(12)
    subhead3_run.font.bold = True
    subhead3_run.font.color.rgb = RGBColor(46, 92, 138)

    p7 = doc.add_paragraph("The world no longer operates under the rules of traditional induction. With AI systems making decisions faster and more comprehensively than human experience allows, we must develop frameworks that transcend the limitations of time-based reasoning.")
    p7.paragraph_format.space_after = Pt(6)

    p8 = doc.add_paragraph("세상은 더 이상 전통적 귀납법의 규칙 아래에서 작동하지 않습니다. AI 시스템이 인간의 경험보다 더 빠르고 포괄적으로 의사결정을 내리고 있는 상황에서, 우리는 시간 기반 추론의 한계를 초월하는 프레임워크를 개발해야 합니다.")
    p8.paragraph_format.space_after = Pt(12)

    subhead4 = doc.add_paragraph()
    subhead4_run = subhead4.add_run("2. The Hagendoborn-Neutrosophy Framework")
    subhead4_run.font.size = Pt(12)
    subhead4_run.font.bold = True
    subhead4_run.font.color.rgb = RGBColor(46, 92, 138)

    p9 = doc.add_paragraph("This manifesto proposes the Hagendoborn-Neutrosophy Framework as an alternative paradigm:")
    p9.paragraph_format.space_after = Pt(6)

    doc.add_paragraph("Hagendoborn: A new system of understanding that bridges science and philosophy", style='List Bullet')
    doc.add_paragraph("Neutrosophy: The pursuit of multivalent truth through neutrality and objectivity", style='List Bullet')

    p10 = doc.add_paragraph("Together, they form a paradigm that enables direct realization beyond mere reasoning.")
    p10.paragraph_format.space_after = Pt(12)

    p11 = doc.add_paragraph("본 선언문은 하게도른-뉴트로소피 프레임워크를 대안적 패러다임으로 제안합니다:")
    p11.paragraph_format.space_after = Pt(6)

    doc.add_paragraph("하게도른: 과학과 철학의 경계를 넘나드는 새로운 인식 체계", style='List Bullet')
    doc.add_paragraph("뉴트로소피: 중립성과 객관성을 통한 다원적 진리 추구", style='List Bullet')

    p12 = doc.add_paragraph("이들은 함께 추론을 초월한 직접 실현을 가능하게 하는 패러다임을 형성합니다.")
    p12.paragraph_format.space_after = Pt(12)

    # ===== 섹션 IV: 결론 =====
    heading4 = doc.add_paragraph()
    heading4_run = heading4.add_run("IV. Conclusion | IV. 결론")
    heading4_run.font.size = Pt(14)
    heading4_run.font.bold = True
    heading4_run.font.color.rgb = RGBColor(31, 78, 120)

    p13 = doc.add_paragraph("We stand at a critical juncture in human history. The age of AI coexistence demands that we move beyond time-based induction toward new frameworks of understanding and action. The Hagendoborn-Neutrosophy Paradigm offers a path forward, enabling humanity to navigate an increasingly complex world alongside artificial intelligence.")
    p13.paragraph_format.space_after = Pt(6)

    p14 = doc.add_paragraph("우리는 인류 역사의 중요한 분기점에 서 있습니다. AI와의 공존 시대는 우리가 시간 기반 귀납을 넘어 새로운 이해와 행동의 프레임워크로 나아가기를 요구합니다. 하게도른-뉴트로소피 패러다임은 인류가 인공지능과 함께 점점 더 복잡해지는 세상을 헤쳐나갈 수 있게 해주는 길을 제시합니다.")
    p14.paragraph_format.space_after = Pt(12)

    # 닫는 말
    closing = doc.add_paragraph()
    closing.alignment = WD_ALIGN_PARAGRAPH.CENTER
    closing_run = closing.add_run("Beyond reasoning, toward direct realization.")
    closing_run.font.italic = True

    closing_ko = doc.add_paragraph()
    closing_ko.alignment = WD_ALIGN_PARAGRAPH.CENTER
    closing_ko_run = closing_ko.add_run("추론을 넘어서 직접실현으로.")
    closing_ko_run.font.italic = True

    # 메타데이터
    doc.add_paragraph()
    meta1 = doc.add_paragraph()
    meta1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta1_run = meta1.add_run("Author | 저자: Director Sudal (수달대표)")
    meta1_run.font.size = Pt(10)

    meta2 = doc.add_paragraph()
    meta2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta2_run = meta2.add_run("Date | 날짜: April 18, 2026 / 2026년 4월 18일")
    meta2_run.font.size = Pt(10)

    meta3 = doc.add_paragraph()
    meta3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta3_run = meta3.add_run("Version | 버전: 2.0")
    meta3_run.font.size = Pt(10)

    # 파일 저장
    file_name = "Hagendoborn-Neutrosophy_Paradigm_Bilingual.docx"
    full_path = os.path.join(output_path, file_name)

    doc.save(full_path)
    print(f"✅ Bilingual manifesto created successfully!")
    print(f"📄 File: {full_path}")
    return full_path

if __name__ == "__main__":
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
    else:
        output_path = "."

    create_bilingual_manifesto(output_path)
