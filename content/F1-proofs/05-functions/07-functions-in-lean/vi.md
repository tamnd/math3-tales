---
title: Người thư ký đọc những tấm vé
form: 2
quote: "Ông đọc rồi chứ? Đúng. Thế ông có thích không?"
by: "Ông Loxenn hỏi ở ô cửa nhỏ. Câu thứ hai đến giờ vẫn chưa có trả lời"
---

Ô cửa nhỏ có song sắt, và sáng Chủ nhật thì bên trong có ánh đèn. Nhìn vào, người ta thấy hai ống tay áo xám, một ngọn đèn và một con dấu. Đó là người thư ký. Giấy nào đẩy qua khe, người thư ký cũng đọc từng dòng một, rồi nói "đúng" hoặc "không". Chưa ai nghe được từ thứ ba.

Mọi quy tắc của phòng gửi áo phải qua ô cửa này trước buổi tối. Cho đến nay ông Loxenn chỉ giữ chúng trong đầu, và hôm nay là ngày làm việc cuối cùng của ông. Oliver bắt đầu bằng quy tắc chắc chắn nhất. Chiếc ô của vé $n$ treo ở móc $2n$, nên không hai chiếc ô nào chung một móc. Cậu đẩy qua khe một trăm tấm vé, tấm nào cũng ghi số móc, và không số móc nào xuất hiện hai lần.

Người thư ký đọc hết, đặt tấm cuối cùng xuống rồi nói "không". Những tấm vé ấy sai ở đâu?

## Một trăm tấm vé nói được gì

Chẳng sai ở đâu cả.

| Vé | 1 | 2 | 3 | 99 | 100 |
|---|---:|---:|---:|---:|---:|
| Móc treo ô | 2 | 4 | 6 | 198 | 200 |

Một trăm tấm vé cho thấy trong một trăm chiếc ô đầu tiên, không có hai chiếc nào chung móc. Giả sử quy tắc chỉ dành cho 120 tấm vé của nhà hát thì thêm hai mươi tấm nữa là xong việc, vì khi ấy trường hợp nào cũng đã được thử. Nhưng quy tắc dán trên tường ghi là "với mọi số". Sau vé 100 còn vé 101, cứ thế không bao giờ hết, và về những vé ấy thì chồng giấy của Oliver chẳng nói gì.

![Hình 1. Oliver trước ô cửa nhỏ. Một trăm tấm vé đều đúng, nhưng như thế chưa đủ.](figs/01-vi.svg)

::: {.verse}
**Một trăm tấm vé**

| Trăm tờ vé đúng đưa vào,
| đọc xong trăm lượt, cớ nào lại "không"?
| Phía sau còn một hàng đông,
| vé trăm linh một chờ mong một lời.
|
| Số thì đếm mãi không thôi,
| trăm tờ nói hộ mọi người được sao?
:::

Thứ người thư ký chờ là một **chứng minh**: một bài viết mà dòng nào cũng có lý do, lấy từ các dòng trước hoặc từ những điều đã cho. Để soát một bài như thế, chỉ cần kiên nhẫn và không cần ý kiến riêng, cho nên máy tính cũng làm được. Chương trình làm việc này gọi là **trợ lý chứng minh**. Chương trình trong mục này tên là Lean, và người thư ký là hình ảnh của chương trình ấy. Bạn không cần máy tính để đọc tiếp.

Muốn nói chuyện với Lean thì phải dùng ngôn ngữ của Lean. Quy tắc treo ô viết ra như sau:

```lean
def double : ℕ → ℕ := fun n => 2 * n

#eval double 7          -- 14
#eval (fun n : ℕ => n ^ 2) 7   -- 49
```

Dòng đầu đặt cho quy tắc một cái tên, `double`, nghĩa là "gấp đôi". Sau dấu hai chấm là **kiểu** của hàm. Ở đây `ℕ → ℕ` cho biết: đưa vào một số tự nhiên, hàm cho ra một số tự nhiên. Đó chính là tập xác định và tập đích ở mục 5.1, và hàm nào Lean cũng đòi có đủ hai thứ ấy. Rồi mới đến bản thân quy tắc: `fun n => 2 * n` đọc là "$n$ ứng với $2n$".

Hai dòng có `#eval` không phải là chứng minh. Đó là lời nhờ Lean tính một giá trị, việc này không cần đến người thư ký. Lean viết `double 7`, không dùng dấu ngoặc. Phần sau hai dấu gạch là lời ghi cho người đọc, ở đây là kết quả. Trong dòng cuối, quy tắc không có tên. Quy tắc ấy lấy bình phương, và với số 7 thì cho 49.

![Hình 2. Một hàm mang theo kiểu của mình. Kiểu cho biết được đưa gì vào và hàm sẽ cho ra gì.](figs/02-vi.svg)

## Hai cái tên, một vị khách

Làm sao nói về mọi con số chỉ trong vài dòng? Ông Loxenn nhớ ra một chuyện. Ngày xưa, trong danh sách khách quen của ông có hai người. Ông kín đáo, chỉ gọi họ là ông $a$ và ông $b$. Mỗi khách quen có một cái móc riêng, và không bao giờ hai vị khách chung một móc. Thế mà ông $a$ có móc 12, ông $b$ cũng móc 12. Suốt một mùa đông, ông Loxenn ái ngại cho ông $b$, người chỉ đến vào những hôm ông $a$ vắng mặt. Sang xuân ông mới hiểu. Chỉ có một vị khách thôi, và vị ấy đã ghi tên hai lần.

![Hình 3. Trong danh sách có hai cái tên mà chỉ có một cái móc. Nếu không móc nào chung thì hai tên là của cùng một vị khách.](figs/03-vi.svg)

Câu mà người thư ký cần nằm ngay ở đây. "Không móc nào chung" nghĩa là: hễ hai cái tên $a$ và $b$ có cùng một móc thì đó là hai cái tên của cùng một thứ. Ta không cần biết đó là thứ nào, nên một câu ấy nói được về tất cả. Ở mục 5.4, hàm như vậy được gọi là đơn ánh.

Để viết điều này, Lean cần vài ký hiệu. `∀` đọc là "với mọi", `∃` đọc là "tồn tại". Mũi tên giữa hai mệnh đề là "nếu, thì", còn `∧` đọc là "và". Hai chữ `α` và `β` chỉ tập xác định và tập đích. Số tự nhiên thì có kiểu `ℕ`, còn mệnh đề thì có kiểu `Prop`. Trong thư viện của Lean, ba khái niệm ở mục 5.4 được viết như sau, ở đây có giản lược đôi chút:

```lean
def Function.Injective (f : α → β) : Prop :=
  ∀ a₁ a₂, f a₁ = f a₂ → a₁ = a₂

def Function.Surjective (f : α → β) : Prop :=
  ∀ b, ∃ a, f a = b

def Function.Bijective (f : α → β) : Prop :=
  Function.Injective f ∧ Function.Surjective f
```

Hãy đọc to dòng thứ hai: với mọi $a_1$ và $a_2$, nếu $f(a_1)=f(a_2)$ thì $a_1=a_2$. Tức là không có móc chung. Định nghĩa tiếp theo nói: với mỗi cái móc $b$ đều tồn tại một thứ treo ở đó, tức là không có móc trống. Định nghĩa thứ ba đòi cả hai điều. Ta sẽ chỉ cần định nghĩa đầu.

## Ba dòng trước ô cửa

Oliver quay lại, lần này mang theo hai cái tên thay cho một trăm tấm vé. Cậu viết: "Gọi $a$ và $b$ là hai vé có cùng móc treo ô. Vậy $a$ và $b$ là cùng một vé."

Lại "không", và lần này là vì chữ "vậy". Câu thứ hai chính là điều cậu phải chứng minh, mà cậu chưa đưa ra lý do nào. Cậu còn chưa dùng đến cách tính số móc.

Nếu hai móc trùng nhau thì $2a=2b$. Nếu $a$ nhỏ hơn $b$ thì $2a$ phải nhỏ hơn $2b$. Nếu $a$ lớn hơn thì $2a$ phải lớn hơn. Cả hai điều đều không xảy ra, nên $a=b$. Viết bằng Lean, ta có:

```lean
example : Function.Injective double := by
  intro a b h
  have h2 : 2 * a = 2 * b := h
  omega
```

| Dòng | Dòng ấy nói gì | Còn phải chứng minh |
|---|---|---|
| `example ... := by` | Đây là điều khẳng định, và sau đây là các bước | Quy tắc treo ô là đơn ánh |
| `intro a b h` | Gọi $a$ và $b$ là hai cái tên. Tờ giấy `h` ghi rằng chúng có cùng một móc | $a=b$ |
| `have h2 ... := h` | Theo định nghĩa, `double a` là $2a$. Vậy tờ `h` đã là lý do cho $2a=2b$ | $a=b$ |
| `omega` | Phần còn lại chỉ là tính toán | không còn gì |

Từ `omega` gọi một người giúp việc bên trong Lean. Người ấy trả lời được những câu hỏi về số nguyên trong đó các số chưa biết chỉ được cộng, so sánh hoặc nhân với những số cho sẵn. Câu hỏi này thuộc loại đó.

Người thư ký nói "đúng", giọng không khác gì lúc trước.

![Hình 4. Điều khẳng định, và bên dưới là ba dòng của chứng minh. Mỗi dòng chỉ dùng những gì đứng trên nó.](figs/04-vi.svg)

## Đi lùi từ đích

Alice có một quy tắc gồm hai bước. Bước thứ nhất, $f$, cho mỗi vị khách một tấm vé, và không hai khách nào chung vé. Bước thứ hai, $g$, cho mỗi tấm vé một móc treo ô, và không hai vé nào chung móc. Vậy hẳn là không hai khách nào chung móc. Cô không biết phải bắt đầu ra sao, nên cô bắt đầu từ chỗ kết thúc.

Gọi $a$ và $b$ là hai cái tên của những vị khách có cùng một móc. Cô phải chứng minh đó là cùng một khách. Biết điều gì thì đủ? Biết hai người có cùng một vé là đủ. Còn để có cùng một vé, biết điều gì thì đủ? Biết hai vé có cùng một móc là đủ, mà điều này đã cho sẵn.

| Trong Lean | Bằng lời | Còn phải chứng minh |
|---|---|---|
| `intro a b h` | $a$ và $b$ có cùng một móc, tờ `h` ghi điều đó | cùng một khách |
| `apply hf` | Bước thứ nhất không cho hai khách chung vé, nên cùng vé là đủ | cùng một vé |
| `apply hg` | Bước thứ hai không cho hai vé chung móc, nên cùng móc là đủ | cùng một móc |
| `exact h` | Đây đúng là điều ghi trong tờ `h` | không còn gì |

Ở đây `hf` và `hg` là hai điều đã cho: $f$ là đơn ánh, và $g$ là đơn ánh. Lệnh `apply` dùng một điều đã biết, còn lệnh `exact` nộp đúng thứ đang được hỏi. Ta được phép đi lùi như thế vì mỗi bước đều nói "chừng này là đủ". Còn nếu hỏi từ đích suy ra được gì thì vô ích. Cùng một khách thì cùng một vé, điều ấy đúng, nhưng không giúp ta chứng minh rằng đó là cùng một khách.

![Hình 5. Ở trên là đường của vị khách đến cái móc. Ở dưới là đường của chứng minh, từ đích lùi về điều đã cho.](figs/05-vi.svg)

## Điều người thư ký không biết

Oliver bắt đầu bạo dạn. Cậu muốn chứng minh rằng trên thanh treo dài, móc nào cũng có ô, nên cậu đưa vào câu: "Mỗi chiếc ô đều có một cái móc." Câu trả lời là "đúng", và cậu đánh dấu vào danh sách.

Ông Loxenn nhìn thanh treo rồi chỉ vào móc 7. Không chiếc ô nào treo ở đó, vì $2n$ không bao giờ bằng 7. Người thư ký không hề nhầm. Câu của Oliver đúng, mà đúng với mọi hàm trên đời. Điều cậu định nói là "Mỗi cái móc đều có một chiếc ô". Hai chữ đã đổi chỗ cho nhau, và người ngồi sau song sắt không thể biết người đứng trước nghĩ gì trong đầu.

![Hình 6. Câu Oliver đã viết và câu cậu định nói. Chỉ câu thứ nhất đúng.](figs/06-vi.svg)

Còn một cái bẫy nữa cùng loại. Trong Lean, hàm nào cũng phải có giá trị tại mọi đầu vào. Vì thế trên các số tự nhiên, Lean trả lời `2 - 5` là `0`. Ai cứ nghĩ đến phép trừ học ở trường thì có thể chứng minh được một câu đúng, có điều câu ấy nói về một phép trừ khác.

Vậy công việc được chia đôi. Người thư ký kiểm tra từng dòng. Nếu người ấy nói "đúng" với một chứng minh dài ba trăm trang, thì độc giả cần đọc kỹ điều khẳng định cùng các định nghĩa trong đó, và không phải dò từng trang để tìm chỗ hở. Nhưng tìm ra điều khẳng định và các lý do là việc của con người, và chỉ con người mới xét được câu viết ra có đúng ý mình không. Muốn thế, hãy đọc to và chậm câu ấy lên trước khi đẩy qua khe.

## Con đường đã đi

![Hình 7. Từ một trăm ví dụ đến một chứng minh mà người soát chẳng cần có ý kiến riêng.](figs/07-vi.svg)

::: {.verse}
**Hai cái tên**

| Sổ đề hai khách đàng hoàng
| mà chung một móc trên hàng bấy lâu.
| Đã rằng không móc chung nhau
| thì hai tên ấy trước sau một người.
|
| Khi chưa biết lối tới nơi,
| đứng từ chỗ cuối mà dời bước lui.
:::

Đến chiều, mọi quy tắc đều đã qua ô cửa. Người thư ký cất con dấu vào hộp rồi khép cánh cửa lại, không nói một lời. Ông Loxenn treo ba chiếc áo lên một thanh treo nhỏ có ba cái móc và đưa cho Oliver. Buổi tối cuối cùng này, ông bảo, ông muốn được thấy đúng một lỗi: hoặc có móc chung mà không có móc trống, hoặc có móc trống mà không có móc chung. Oliver có chiều được ông không?

## Bí mật toán học

> **Việc kiểm tra.** Trợ lý chứng minh đọc một mệnh đề cùng một chứng minh và kiểm tra từng bước. Câu "đúng" nói rằng mệnh đề, theo đúng cách nó được viết, đã được chứng minh. Câu "không" chỉ nói rằng bài viết này không phải là một chứng minh. Mệnh đề vẫn có thể đúng.
>
> **Kiểu.** `f : α → β` nghĩa là $f$ là một hàm có tập xác định `α` và tập đích `β`. Hàm ấy có giá trị tại mọi phần tử của `α`. Các mệnh đề có kiểu `Prop`.
>
> **Để chứng minh một hàm là đơn ánh.** Lấy $a$ và $b$ trong tập xác định với $f(a)=f(b)$. Hãy chứng minh $a=b$.
>
> **Hàm hợp.** Nếu $f:A\to B$ và $g:B\to C$ là đơn ánh thì $g\circ f$ là đơn ánh. Từ $g(f(a))=g(f(b))$ suy ra $f(a)=f(b)$, vì $g$ là đơn ánh, rồi suy ra $a=b$, vì $f$ là đơn ánh.
>
> **Các ký hiệu khác trong Lean.** Ảnh của $S$ là `f '' S`, tạo ảnh của $T$ là `f ⁻¹' T`. Hàm hợp là `g ∘ f`. Định lý ở mục 5.5, rằng $f$ có hàm ngược khi và chỉ khi $f$ là song ánh, mang tên `Function.bijective_iff_has_inverse`.

Trong khung, chứng minh về hàm hợp đi xuôi, từ cái móc đã cho đến vị khách. Alice thì đi ngược lại. Đó là cùng một chứng minh, và Lean chấp nhận cả hai chiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ví dụ không chứng minh được "với mọi" | Một trăm tấm vé và một tiếng "không" | Để thấy còn thiếu điều gì |
| Hai cái tên | Vị khách ghi tên hai lần | Để chứng minh rằng không có gì chung |
| Kiểu của hàm | Một khe để đưa vào, một khe để cho ra | Để biết được hỏi quy tắc điều gì |
| Chứng minh đi lùi | Câu hỏi "biết điều gì thì đủ?" | Để tìm được chỗ bắt đầu |
| Câu viết và ý định | "Mỗi chiếc ô đều có một cái móc" | Để tự kiểm tra điều người thư ký không kiểm tra được |

## Thử nghĩ xem

1. Một quy tắc được viết là `fun n : ℕ => n + 1`. Kiểu của quy tắc ấy là gì, và với số 4 thì cho ra số nào?
2. Chiếc áo của vé $n$ treo ở móc $2n-1$. Hãy dùng hai cái tên để chứng minh rằng không có hai chiếc áo nào chung móc.
3. Có người muốn chứng minh $a=b$ và nhận xét: "Nếu $a=b$ thì $a^2=b^2$, mà ở đây $a^2=b^2$ đúng." Vì sao nhận xét ấy không giúp được gì?

::: {.answers}
**Lời giải.** 1. Kiểu là `ℕ → ℕ`, và với số 4 thì giá trị là 5. 2. Gọi $a$ và $b$ là hai vé có $2a-1=2b-1$. Cộng 1 vào hai vế: $2a=2b$. Chia đôi hai vế: $a=b$. Vậy hai cái tên có cùng móc là cùng một vé. 3. Bước ấy đi sai chiều. Ta cần suy ra $a=b$ từ $a^2=b^2$, mà điều này nói chung là sai: $(-3)^2=3^2$ nhưng $-3\neq3$.
:::

## Ghi chú lịch sử

**Dài gần gấp bốn.** Từ năm 1968, nhà toán học Hà Lan N. G. de Bruijn xây dựng Automath, một ngôn ngữ viết toán chính xác đến mức máy tính kiểm tra được. Cả một cuốn sách đã được dịch sang ngôn ngữ này, cuốn *Grundlagen der Analysis* của Landau, trong đó các con số được xây dựng từ đầu. De Bruijn nhận thấy bản dịch dài hơn sách, nhưng tỉ lệ dài hơn ấy gần như không đổi: tỉ lệ này "không tăng lên khi ta đọc xa hơn trong cuốn sách". Về sau Freek Wiedijk nén cả hai bản của cuốn sách Landau trên máy tính rồi so sánh. Bản dành cho máy dài gấp 3,7 lần.

*Nguồn: Freek Wiedijk, "The de Bruijn factor", Đại học Radboud Nijmegen. MacTutor, "Nicolaas de Bruijn".*

**Hai văn bản, một con số.** Với mỗi tệp, máy tính có thể tính ra một con số ngắn, giống như một tấm vé. Nếu hai tệp có cùng vé, người ta coi đó là cùng một tệp. Nhưng các tệp có thể tạo ra nhiều hơn hẳn số vé, nên ở đâu đó phải có hai tệp khác nhau chung một vé, và người ta mong rằng không ai tìm ra. Tháng 2 năm 2017, viện CWI ở Amsterdam và Google đưa ra hai tệp PDF khác nhau có cùng vé. Cách tính vé ấy tên là SHA-1, khi đó đã hơn hai mươi năm tuổi. Để tìm ra, họ đã cần 9.223.372.036.854.775.808 phép tính. Họ khuyên mọi người chuyển sang một cách mới hơn.

*Nguồn: Google Security Blog, "Announcing the first SHA1 collision", ngày 23 tháng 2 năm 2017.*
