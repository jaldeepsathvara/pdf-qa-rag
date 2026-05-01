import { Component, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Rag } from '../../services/rag';

interface ChatMessage {
  question: string;
  answer: string;
  sources: string[];
  showSources: boolean;
}

@Component({
  selector: 'app-chat',
  imports: [CommonModule, FormsModule],
  templateUrl: './chat.html',
  styleUrl: './chat.css',
  standalone: true,
})
export class Chat {
  selectedFile: File | null = null;
  uploadStatus: string = '';
  question: string = '';
  isUploading: boolean = false;
  isAsking: boolean = false;
  pdfReady: boolean = false;
  chatHistory: ChatMessage[] = [];

  constructor(private ragService: Rag, private cdr: ChangeDetectorRef) {}

  onFileSelected(event: any) {
    this.selectedFile = event.target.files[0];
    this.uploadStatus = '';
    this.pdfReady = false;
    this.chatHistory = [];
  }

  uploadPdf() {
    if (!this.selectedFile) return;
    this.isUploading = true;
    this.ragService.uploadPdf(this.selectedFile).subscribe({
      next: (res) => {
        this.uploadStatus = `✅ ${res.message} (${res.total_chunks} chunks)`;
        this.pdfReady = true;
        this.isUploading = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.uploadStatus = '❌ Upload failed.';
        this.isUploading = false;
        this.cdr.detectChanges();
      }
    });
  }

  askQuestion() {
    if (!this.question.trim()) return;
    const currentQuestion = this.question;
    this.question = '';
    this.isAsking = true;

    this.ragService.askQuestion(currentQuestion).subscribe({
      next: (res) => {
        this.chatHistory.push({
          question: currentQuestion,
          answer: res.answer,
          sources: res.sources,
          showSources: false
        });
        this.isAsking = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.chatHistory.push({
          question: currentQuestion,
          answer: '❌ Error getting answer.',
          sources: [],
          showSources: false
        });
        this.isAsking = false;
        this.cdr.detectChanges();
      }
    });
  }

  toggleSources(msg: ChatMessage) {
    msg.showSources = !msg.showSources;
  }
}