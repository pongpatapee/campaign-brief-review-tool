interface Props {
  onSubmit: (content: string) => void;
  loading: boolean;
}

export default function BriefInput({ onSubmit, loading }: Props) {
  function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget;
    const content = (form.elements.namedItem('content') as HTMLTextAreaElement).value.trim();
    if (content) onSubmit(content);
  }

  return (
    <form onSubmit={handleSubmit}>
      <textarea
        name="content"
        rows={12}
        cols={80}
        placeholder="Paste your campaign brief here..."
        disabled={loading}
      />
      <br />
      <button type="submit" disabled={loading}>
        {loading ? 'Reviewing...' : 'Review Brief'}
      </button>
    </form>
  );
}
