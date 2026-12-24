import { MyComposition } from "./Composition";
import { V2Composition } from "./V2";
import { UclComposition } from "./Ucl";
import { DuelloComposition } from "./Duello";
import { FilmCompositions } from "./Film";
import { IlkComposition } from "./Ilk";
import { Ilk2Composition } from "./Ilk2";
import { Ilk3Compositions } from "./Ilk3";
import { Ilk5Compositions } from "./Ilk5";
import { Ilk7Compositions } from "./Ilk7";
import { SaneComposition } from "./Sane";
import { TahminComposition } from "./Tahmin";
import { SimeoneComposition } from "./Simeone";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <MyComposition />
      <V2Composition />
      <UclComposition />
      <DuelloComposition />
      <FilmCompositions />
      <IlkComposition />
      <Ilk2Composition />
      <Ilk3Compositions />
      <Ilk5Compositions />
      <Ilk7Compositions />
      <SaneComposition />
      <TahminComposition />
      <SimeoneComposition />
    </>
  );
};
