import { type FormEvent } from 'react';

interface Props {
  onSubmit: (content: string) => void;
  loading: boolean;
}

export default function BriefInput({ onSubmit, loading }: Props) {
  function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget;
    const content = (form.elements.namedItem('content') as HTMLTextAreaElement).value.trim();
    if (content) onSubmit(content);
  }

  return (
    <form className="brief-form" onSubmit={handleSubmit}>
      <textarea
        name="content"
        rows={14}
        placeholder="Paste your campaign brief here..."
        disabled={loading}
      />
      <button className="btn-primary" type="submit" disabled={loading}>
        {loading ? 'Reviewing…' : 'Review Brief'}
      </button>
    </form>
  );
}
