import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class Rag {
  private baseUrl = 'http://localhost:8000/';

  constructor(private http: HttpClient) {}

  uploadPdf(file: File): Observable<any> {
    const formData = new FormData();
    formData.append('file', file);

    return this.http.post(`${this.baseUrl}upload_pdf`, formData);
  }

  askQuestion(question: string): Observable<{ answer: string; sources: string[] }> {
    return this.http.post<{ answer: string; sources: string[] }>(`${this.baseUrl}ask`, {
      question,
    });
  }
}
