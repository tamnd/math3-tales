---
title: Người thư ký hỏi ai đi trước
form: 2
quote: "Người thư ký bảo được. Cháu kể luôn cho ông ấy nghe chuyện nhà mình, thì ông ấy im."
by: "Oliver, trong thư gửi cô"
---

Hôm ấy là thứ Bảy, và mọi người kéo nhau đến văn phòng có ô cửa nhỏ. Qua ô cửa ấy chỉ đút lọt giấy, nên ông khách nhà số $7$ đành để cái ghế ở ngoài. Cùng đi có ông khách với tờ giấy gấp tư, bà Kennax với cổ tay áo dính mực, Alice, Oliver, và giáo sư Abel, người biết thứ tiếng ở đó. Sau song sắt là người thư ký. Ông đọc từng bước của một chứng minh, rồi nói "được" hoặc "không". Chưa ai nghe ông nói câu gì khác.

Cửa với chìa thì ông không biết là gì, trừ khi có người giải nghĩa trước, từng dòng một. Nhưng các số nguyên thì ông quen từ lâu. Vậy nên Oliver muốn mở đầu bằng một việc dễ. Cậu nghĩ, mỗi số đều có một số kéo nó về $0$: với $5$ thì là $-5$, với $-3$ thì là $3$. Cậu viết ra, lòng rất yên tâm.

1. *Tồn tại $y$ sao cho với mọi $x$: $x+y=0$.*
2. *Lấy $y=-x$.*
3. *Khi đó $x+y=x-x=0$.*

Cậu đẩy tờ giấy qua song sắt. Người thư ký đọc dòng thứ nhất, đọc dòng thứ hai, rồi trả lời "không". Nhưng $5$ với $-5$ đúng là ra $0$ kia mà! Thế thì "không" là không chỗ nào?

## Cái gói có hai thứ bên trong

Giáo sư Abel khuyên nên bắt đầu từ chuyện nhỏ hơn. *Có một số tự nhiên mà bình phương là $49$.* Phải đưa cái gì thì một người không tin ai mới chịu?

Phải đưa một cái gói, trong đó có hai thứ. Thứ nhất là vật chứng: $7$. Thứ hai là lý do vì sao nó hợp: $7\cdot7$ là $49$. Viết bằng thứ tiếng ở đó, gọi là **Lean**, thì nó như thế này.

```lean
example : ∃ n : ℕ, n * n = 49 := ⟨7, rfl⟩
```

Chưa từng thấy một chương trình nào cũng đọc được dòng ấy. Chữ `example` báo rằng sắp có một mệnh đề. Rồi đến mệnh đề: tồn tại $n$ trong các số tự nhiên, `ℕ`, sao cho $n\cdot n=49$. Dấu sao là dấu nhân. Sau dấu `:=` là chứng minh, tức là cái gói. Hai dấu ngoặc nhọn là sợi dây buộc quanh gói. Nằm trước là `7`, nằm sau là `rfl`, một chữ ngắn có nghĩa "cứ tính cả hai vế, sẽ ra cùng một thứ".

Người thư ký tính. $7\cdot7$ ra $49$, và vế bên kia cũng là $49$. Được. Nếu gói số $8$ thì ông tính ra $64$ và trả lời "không". Còn nếu chỉ gói mỗi số $7$, không kèm lý do? Vẫn là "không", dù con số ấy hợp và mệnh đề thì đúng.

![Hình 1. Ba cái gói cho mệnh đề "có một số tự nhiên mà bình phương là 49". Trong gói phải có vật chứng và một lý do khớp với nó.](figs/01-vi.svg)

## Cái cối xay cho chữ "mọi"

*Với mỗi $x$, tồn tại $y$ mà $x+y=0$.* Câu này khó gói hơn. Các số $x$ không bao giờ hết, vậy các gói cũng sẽ không bao giờ hết, mà khe cửa thì chỉ rộng bằng bàn tay.

Vì thế ta đưa một cái cối xay. Thả một con số vào miệng cối, và bên dưới rơi ra cái gói làm sẵn cho con số ấy. Người thư ký không phải quay tay cối mãi mãi. Ông đọc xem cối được đóng thế nào. Ông lấy một $x$ mà ông chỉ biết nó là số nguyên, theo nó đi qua cái cối, rồi xem cái gì rơi ra. Nếu gói ấy tốt cho $x$ **tùy ý** này thì nó tốt cho mọi $x$. Đó chính là cách chứng minh "với mọi" của hôm thứ Ba.

| Thả vào: $x$ | Vật chứng trong gói: $-x$ | Lý do trong gói |
|---:|---:|---|
| $5$ | $-5$ | $5+(-5)=0$ |
| $0$ | $0$ | $0+0=0$ |
| $-3$ | $3$ | $-3+3=0$ |

```lean
example : ∀ x : ℤ, ∃ y : ℤ, x + y = 0 := fun x => ⟨-x, by ring⟩
```

`ℤ` là các số nguyên, kể cả số âm. `fun x =>` là miệng cối: *đưa cho tôi một $x$, tôi sẽ trả lại thứ đứng sau mũi tên.* Sau mũi tên là một cái gói. Vật chứng là `-x`, còn lý do là `by ring`. Chữ `by` báo rằng sắp có một lệnh. Lệnh `ring` gọi một người phụ việc rành các quy tắc cộng và nhân, và người ấy chỉ ra rằng $x+(-x)$ là $0$. Người thư ký soát lại cả việc của người phụ. Rồi ông nói "được".

![Hình 2. Cái cối xay. Người thư ký thả một con số vào, và rơi ra một gói có vật chứng cùng lý do dành riêng cho con số ấy.](figs/02-vi.svg)

Cái cối như thế còn dùng được vào việc khác, không chỉ để nghe một chữ "được". Về sau ai cần trường hợp $x=5$ thì cứ thả $5$ vào, và được chứng minh cho số $5$. Mà muốn đóng được cối thì phải nói rõ tìm vật chứng bằng cách nào. Vì vậy chứng minh rằng câu hỏi nào cũng có đáp số có thể chứa luôn cách tìm ra đáp số.

## Cái tên chưa ai gọi

Giờ ta xem lại tờ giấy của Oliver. Mệnh đề của cậu mở đầu bằng *tồn tại $y$*. Vậy cậu phải đưa một cái gói, và vật chứng phải nằm sẵn trong đó trước mọi chuyện khác. Mà cậu đã gói cái gì? $-x$. Người thư ký tìm một $x$. Chưa có $x$ nào bước vào cả. Phải đến nửa sau của dòng nó mới được gọi. Dấu trừ đứng trước một cái tên chưa ai gọi.

Vậy chỗ hỏng là dòng $2$, không phải dòng $3$. Phép cộng thì đúng. Nhưng ở dòng $2$ Oliver đã dùng một $x$ mà mãi sau mới đến.

![Hình 3. Vẫn những mảnh ấy, xếp theo hai thứ tự. Ở trên, x vào trước và cái gói được phép dùng nó. Ở dưới, gói đã buộc xong khi chưa có x nào.](figs/03-vi.svg)

Đây là trò chơi hôm thứ Năm, và người thư ký chơi mà không cần nhấc một ngón tay. Ai đứng bên trái thì đi trước. Ông hỏi thầm thôi. Ông đọc từ trái sang, và gặp mỗi chữ cái ông xem nó đã được gọi tên hay chưa.

::: {.verse}
**Bên song sắt**

| Gói này một số, một lời,
| Đưa qua song sắt cho người ngồi trong.
| Còn như "với mọi", dày công,
| Đóng ra cái cối, số không cũng vừa.
| Ai vào trước? Chớ nói bừa.
| Tên chưa ai gọi, đừng đưa ra dùng.
:::

"Thế thì cháu gói một con số hẳn hoi vậy," Oliver nói. Cậu thử $0$, thử $7$, thử $-5$. Trong mỗi gói, sau vật chứng phải có một cái cối chỉ ra rằng $x+y=0$ với mọi $x$. Không ai đóng nổi cái cối ấy, vì lần nào Alice cũng tìm được một $x$ làm nó kẹt. Cô tìm bằng cách nào? Cô muốn tổng là $1$ chứ không phải $0$, mà từ $x+y=1$ thì có $x=1-y$.

| Trong gói: $y$ | $x$ của Alice: $1-y$ | $x+y$ |
|---:|---:|---:|
| $0$ | $1$ | $1$ |
| $7$ | $-6$ | $1$ |
| $-5$ | $6$ | $1$ |

Tổng luôn là $1$, không bao giờ là $0$. Ba lần hỏng chưa nói được gì về lần thứ tư, từ hôm có cái hộp bánh ta đã biết thế. Nhưng $1-y$ của Alice là một quy tắc cho ra một $x$ với *mỗi* $y$. Quy tắc như thế thì đóng thành cối được.

## Chữ "được" cho câu phủ định

Người thư ký trả lời "không" thì nghĩa là gì? Chỉ là: tờ giấy này chưa phải chứng minh của mệnh đề này. Mệnh đề vẫn có thể đúng, như câu về số $49$ khi thiếu lý do. Muốn biết chắc một mệnh đề là sai thì phải chứng minh câu phủ định của nó.

Thế là họ nộp câu phủ định: **không** có $y$ nào dùng được cho mọi $x$.

```lean
example : ¬ ∃ y : ℤ, ∀ x : ℤ, x + y = 0 := by
  push Not
  intro y
  exact ⟨1 - y, by omega⟩
```

Sau chữ `by`, chứng minh gồm những lệnh nhỏ, mỗi dòng một lệnh. `push Not` đẩy chữ "không" sang phải, như ta đã làm hôm thứ Tư, và trên đường đi nó lật cả hai lượng từ. Sau đó còn phải chứng minh: với mỗi $y$, tồn tại $x$ mà $x+y\ne0$, nghĩa là $x+y$ khác $0$. `intro y` mời một $y$ tùy ý vào. Đó lại là miệng cối. Ở dòng cuối, `exact` nghĩa là "tôi nộp đúng thứ này", rồi đến cái gói: vật chứng là $1-y$, còn `omega` là người phụ việc chuyên về số nguyên với phép cộng, phép trừ và so sánh. Người ấy thấy rằng $(1-y)+y$ khác $0$.

![Hình 4. Mệnh đề thay đổi qua từng dòng. Chữ "không" đi sang phải, y được gọi vào, và lúc đó mới buộc gói được, vì y đã có mặt.](figs/04-vi.svg)

Trong gói này có $y$, và như thế là được phép. Lần này $y$ đã được gọi từ trước.

"Được," người thư ký nói.

Vậy có bốn kiểu đồ để đưa qua khe cửa, và nhìn mệnh đề là biết cần kiểu nào.

| Mệnh đề | Thứ phải đưa |
|---|---|
| Tồn tại $y$ có tính chất nào đó | Một gói: vật chứng và lý do |
| Mọi $x$ có tính chất nào đó | Một cối xay: từ $x$ ra lý do |
| Với mỗi $x$, tồn tại $y$ | Một cối xay làm ra những cái gói |
| Có một $y$ dùng cho mọi $x$ | Một gói, bên trong có cối xay |

## Điều tờ giấy không nói

Lúc ấy ông khách nhà số $7$ mở tờ giấy của mình ra. Đêm qua giáo sư Abel đã dịch nó, đủ cả $64$ kiểu răng. *Có một và chỉ một kiểu răng mở được cửa số 7.* Người thư ký đọc rồi nói "được". Ông khách cúi xuống sát song sắt. Vậy đêm nay ông ngủ yên được chưa, ông hỏi, khi dưới tấm thảm còn một chiếc chìa nữa? Không có tiếng trả lời.

![Hình 5. Hai câu hỏi. Người thư ký xem chứng minh có khớp với mệnh đề không. Ông khách thì muốn không ai khác vào được nhà, và mệnh đề có nói điều ấy không thì ta phải tự xem.](figs/05-vi.svg)

Đó không phải là khó tính. Người thư ký xem chứng minh có khớp với mệnh đề hay không. Còn mệnh đề có nói đúng điều người ta muốn biết hay không thì ông không thấy được. Mệnh đề nói về kiểu răng thì ông đã soát về kiểu răng. Nếu có ai đề lên đầu trang *Bà Kennax là thợ khóa giỏi nhất thành phố*, rồi bên dưới chứng minh rằng $7\cdot7=49$, thì ông cũng bảo "được", nhưng chỉ là được cho số $49$. Tự mình đọc mệnh đề, thật chậm và từ trái sang, là phần việc còn lại ở bên này song sắt.

## Con đường đã đi

![Hình 6. Cái gì nằm trên cái gì. Cái gói và cái cối nằm dưới cùng, và hai thứ tự được dựng nên từ chúng.](figs/06-vi.svg)

Trên đường về, ông khách xách ghế, còn Oliver cầm chiếc chìa gỉ, vì cậu được ông tặng luôn. Alice vừa đi vừa vẽ lên mặt sau một tờ phiếu. Năm hàng, năm cột, chưa có dấu nào. Nếu ta được tự tay đặt dấu, cô nghĩ, thì đặt được nhiều nhất bao nhiêu dấu để cửa nào cũng có chìa, mà vẫn không có chiếc nào mở được tất cả?

## Bí mật toán học

> **Chứng minh "tồn tại".** Một chứng minh của $\exists x\,P(x)$ là một cặp: một vật chứng $a$, và một chứng minh của $P(a)$.
>
> **Chứng minh "với mọi".** Một chứng minh của $\forall x\,P(x)$ là một hàm: nó nhận một $x$ tùy ý trong miền và trả lại một chứng minh của $P(x)$.
>
> **Hai thứ tự.** Chứng minh của $\forall x\,\exists y\,P(x,y)$ là một hàm làm ra các cặp, và vật chứng được phép phụ thuộc vào $x$. Chứng minh của $\exists y\,\forall x\,P(x,y)$ là một cặp có một hàm bên trong, và vật chứng đã định xong trước khi có $x$.
>
> **Việc kiểm tra nói lên điều gì.** Nếu Lean nhận một chứng minh thì đó là chứng minh của mệnh đề đang viết ở đó. Mệnh đề ấy có phải là điều ta muốn nói hay không thì con người phải tự xét.

Hàm chính là cái cối trong truyện: mỗi thứ đưa vào cho ra một thứ. Trong Lean, `∀` và `∃` là những ký hiệu giống như trong sách, còn `¬` là ký hiệu của "không". Ta đọc `x : ℤ` là "$x$ là một số nguyên". Lean không mất tiền, và bạn có thể nộp thử một dòng ngay trong trình duyệt, ở live.lean-lang.org. Dòng đầu tiên ở đó phải là `import Mathlib`.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| "Tồn tại" là một cặp | Cái gói có vật chứng và lý do | Biết phải đưa ra cái gì |
| "Với mọi" là một hàm | Cái cối có miệng ở trên | Giải quyết vô số trường hợp bằng một bản vẽ |
| Tên phải được gọi trước | Dấu trừ đứng trước một $x$ chưa đến | Tìm ra chỗ sai khi thứ tự bị đảo |
| Phủ định rồi chứng minh | Chữ "không" đi sang phải | Cho thấy một mệnh đề là sai, vì chữ "không" chưa cho thấy điều ấy |
| Người thư ký chỉ xét chứng minh | Câu hỏi về tấm thảm | Tự mình đọc lại mệnh đề |

## Thử nghĩ xem

1. Phải đưa cái gì cho câu *với mỗi số nguyên $x$, tồn tại số nguyên $y$ mà $y>x$*? Hãy nói cái gì được thả vào cối, và trong gói có gì.
2. Trong một dòng Lean có gói `⟨4, rfl⟩`, và mệnh đề là `∃ n : ℕ, n + n = 8`. Vật chứng là gì, và người thư ký tính cái gì?
3. *Tồn tại một số tự nhiên $x$ sao cho với mọi số tự nhiên $m$: $x\le m$.* Ở đây "tồn tại" đi trước. Người thư ký có buộc phải trả lời "không" chăng? Bạn sẽ gói cái gì?

::: {.answers}
**Lời giải.** 1. Một cái cối làm ra những cái gói. Thả vào một số nguyên $x$, và trong gói có vật chứng $x+1$ cùng lý do $x+1>x$. 2. Vật chứng là $4$. Người thư ký tính $4+4$, ra $8$, rồi so với số $8$ ở vế bên kia. 3. Ông không buộc phải trả lời "không". Vật chứng là $0$, và đi kèm trong gói là một cái cối chỉ ra rằng $0\le m$ với mọi số tự nhiên $m$. Thứ tự có "tồn tại" đứng trước đòi hỏi nhiều hơn, nhưng cũng có lúc ta đáp ứng được.
:::

## Ghi chú lịch sử

**Chứng minh theo lối người ta vẫn nghĩ.** Vào khoảng năm 1930 đã có những hệ thống chính xác để viết các chứng minh, của Gottlob Frege, của Bertrand Russell và của David Hilbert. Gerhard Gentzen, người nhận bằng tiến sĩ ở Göttingen năm 1933, dựng một hệ thống mới gọi là suy diễn tự nhiên, và nó gần hơn với cách các nhà toán học suy luận. Năm 1935 ông công bố nó trên tạp chí *Mathematische Zeitschrift*. Oliver mà biết thì hẳn mừng. Cậu cũng ước sao quy tắc bên ô cửa nhỏ thật gần với lời ta nói bên bàn trà: bạn cứ lấy số nào tùy thích, tôi sẽ nói số nào đi với nó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gerhard Gentzen", MacTutor.*

**Cuốn sách học có ô cửa nhỏ.** Heather Macbeth viết cuốn *The Mechanics of Proof* cho một môn học dành cho người mới bắt đầu ở Fordham University. Mỗi bài toán và mỗi lời giải được viết hai lần, một lần bằng ngôn ngữ toán học thông thường và một lần bằng Lean. Bà giải thích gọn lỏn vì sao lại thêm lời bình bên cạnh: với người mới học chứng minh, hai thứ tiếng ấy "gần như xa lạ ngang nhau". Trong sách có những mục về "với mọi" và về "tồn tại duy nhất", kèm bài tập mà người đọc có thể đem đến ô cửa nhỏ.

*Nguồn: H. Macbeth, "The Mechanics of Proof", lời nói đầu và chương 4, hrmacbeth.github.io/math2001.*
