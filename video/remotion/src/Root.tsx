import { MyComposition } from "./Composition";
import { V2Composition } from "./V2";
import { UclComposition } from "./Ucl";
import { DuelloComposition } from "./Duello";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <MyComposition />
      <V2Composition />
      <UclComposition />
      <DuelloComposition />
    </>
  );
};
