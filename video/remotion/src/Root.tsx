import { MyComposition } from "./Composition";
import { V2Composition } from "./V2";
import { UclComposition } from "./Ucl";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <MyComposition />
      <V2Composition />
      <UclComposition />
    </>
  );
};
