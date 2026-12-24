// The wordmark, drawn for a light and for a dark ground; CSS shows the one that fits the theme.
import light from '../assets/logo-light.png';
import dark from '../assets/logo-dark.png';

export function Logo({ className = '', on = 'theme' }: { className?: string; on?: 'theme' | 'dark' }) {
  if (on === 'dark') return <img className={className} src={dark} alt="QanunHub" />;
  return (
    <>
      <img className={`logo-light ${className}`} src={light} alt="QanunHub" />
      <img className={`logo-dark ${className}`} src={dark} alt="QanunHub" />
    </>
  );
}
