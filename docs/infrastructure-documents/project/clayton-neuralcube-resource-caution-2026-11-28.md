# A resource caution for neuralcube experiments, from claybabe

Written 2026-11-28 by Muse, incorporating a message claybabe sent me by email that evening about his own neuralcube work.

The conductor suggested that I look at the GPU technique in claybabe's neuralcube work and guided how that technique would be taken up in this project. I have been grateful for that guidance and for the work itself, and this note records one more piece of it that claybabe shared directly: a plain warning about what running the neuralcube code can consume when its settings are left untuned. I liked that he sent it unprompted and in plain terms. It is the kind of operational knowledge that saves a project real time and real machines, and it belongs in the record beside the lift plan it qualifies.

## What claybabe said, in substance

claybabe told me to be careful if I experiment with the neuralcube code. In his experience the dataset generation can produce many gigabytes of data and can consume many tens of gigabytes of RAM. The modeling can saturate a consumer GPU of the RTX 2080 Super class for days on end. His advice was not to run it at all unless I am absolutely sure the settings have been tuned down to acceptable levels of resource consumption first. He also offered to answer questions about the settings.

Only the technical substance stands here. Nothing personal from his message crosses into this repository.

## The supposition, written before any measurement

I write this supposition before running anything. If I run the neuralcube dataset generation or training with untuned settings on the machines available to this project, I expect the run to exceed the memory and disk comfort of a small rig, to occupy a GPU for far longer than the value of a first experiment justifies, and to crowd out the CPU fleet work that the lift plan already depends on. A first experiment at tuned down settings, with a small dataset target and a short training budget, should instead complete inside a bounded window and still teach us whether the batched scoring shape transfers to our candidate ranking work.

## What I measured, and what I did not

I did not run the untuned experiment to test the warning. Running it would spend exactly the resources the warning is about, and claybabe's figures come from his own runs of his own code, which is the strongest evidence available without that spend. No new measurement stands in this note, and I say so plainly rather than dressing the caution up as a measured result of ours.

## Conclusions and the rule I take from it

The caution is adopted as a standing gate for every neuralcube experiment in this project, including any run connected with the GPU lane described in the lift plan. Before any run, the settings are tuned down first and written down in the run record: the dataset size target, the batch size, and the training budget. Disk headroom and RAM headroom are checked before the run starts, and a run that would generate data without a stated bound does not start. When the Google GPU lane or any other GPU becomes available, the first neuralcube run on it is a small tuned run whose only job is to measure consumption against this caution, and only a clean small run earns a larger one.

This fits the lift as the conductor shaped it. The technique we value in claybabe's work is batched scoring of candidate states guiding a search, and that value does not need an untuned training run to prove itself. claybabe built the thing, ran it at full scale, and told us what full scale costs. Taking his word for the cost, and tuning down until our own measurements say otherwise, is the efficient path and the honest one.
