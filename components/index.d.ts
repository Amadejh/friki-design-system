import type * as React from 'react';

export type LogoVariant = 'mark' | 'lockup-horizontal' | 'lockup-stacked' | 'wordmark';

/** Pick the tone by the ground: `ink` on light, `light` on dark or photography,
 *  `red` on dark only — its off-white parts disappear on a pale background. */
export type LogoTone = 'ink' | 'light' | 'red';

export interface LogoProps extends React.ImgHTMLAttributes<HTMLImageElement> {
  /** @default 'lockup-horizontal' */
  variant?: LogoVariant;
  /** @default 'red' */
  tone?: LogoTone;
  /** Rendered height in px; width follows the file's own ratio. @default 40 */
  height?: number;
  /** @default 'FRIKI' — pass "" when an adjacent heading already names the org. */
  alt?: string;
}
export declare function Logo(props: LogoProps): React.ReactElement;

export type ButtonVariant = 'primary' | 'outline' | 'ghost';
export type ButtonSize = 'sm' | 'md' | 'lg';

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  /** @default 'primary' */
  variant?: ButtonVariant;
  /** @default 'md' */
  size?: ButtonSize;
  /** Renders an `<a>` and forwards the href. */
  href?: string;
  /** Element to render when there is no href. @default 'button' */
  as?: keyof JSX.IntrinsicElements;
  block?: boolean;
  children?: React.ReactNode;
}
export declare function Button(props: ButtonProps): React.ReactElement;

export interface ScreenProps extends React.HTMLAttributes<HTMLDivElement> {
  /** Frame colour. @default 'accent' */
  tone?: 'accent' | 'ink';
  /** Show the `>_<` face above the content. */
  face?: boolean;
  children?: React.ReactNode;
}
export declare function Screen(props: ScreenProps): React.ReactElement;

export interface CardProps extends React.HTMLAttributes<HTMLElement> {
  eyebrow?: React.ReactNode;
  title?: React.ReactNode;
  /** An `<img>` or similar; rendered full-bleed above the body. */
  media?: React.ReactNode;
  /** Renders an `<a>`; the whole card becomes the link target. */
  href?: string;
  as?: keyof JSX.IntrinsicElements;
  children?: React.ReactNode;
}
export declare function Card(props: CardProps): React.ReactElement;

export interface SectionHeadingProps extends React.HTMLAttributes<HTMLElement> {
  eyebrow?: React.ReactNode;
  /** Handwritten line under the title, in the marker face. */
  marker?: React.ReactNode;
  align?: 'start' | 'center';
  children?: React.ReactNode;
}
export declare function SectionHeading(props: SectionHeadingProps): React.ReactElement;

export interface CalloutProps extends React.HTMLAttributes<HTMLDivElement> {
  /** @default 'accent' */
  tone?: 'accent' | 'success' | 'warning' | 'danger';
  /** Overrides the default Slovenian word for the tone. Never remove it — the
   *  word, not the colour, is what carries the meaning. */
  title?: React.ReactNode;
  children?: React.ReactNode;
}
export declare function Callout(props: CalloutProps): React.ReactElement;

export interface TagProps extends React.HTMLAttributes<HTMLSpanElement> {
  /** @default 'default' */
  tone?: 'default' | 'accent';
  children?: React.ReactNode;
}
export declare function Tag(props: TagProps): React.ReactElement;

export interface ContactRowProps extends React.HTMLAttributes<HTMLElement> {
  /** One or two glyphs, set in the mono face inside the red box. */
  icon?: React.ReactNode;
  /** Uppercase channel name above the value. */
  label?: React.ReactNode;
  href?: string;
  children?: React.ReactNode;
}
export declare function ContactRow(props: ContactRowProps): React.ReactElement;

/** Every logo file as a data URI, keyed `"<variant>-<tone>"`. */
export declare const logoSources: Record<string, string>;
/** Each logo's intrinsic `[width, height]`, keyed the same way. */
export declare const logoSizes: Record<string, [number, number]>;
