---
title: Từ phấn sang đồng
form: 2
quote: "Đồng không biết đỏ mặt, cũng không hiểu nói bóng nói gió."
by: "Bảng treo trên cửa xưởng đúc"
---

Thứ đầu tiên Oliver đúc bằng đồng là chữ LÀM ƠN. Cậu đánh bóng chữ ấy, đặt lên một tấm đồng, rồi đẩy tấm đồng qua khe dưới ô cửa nhỏ. Sau song sắt, một ống tay áo xám động đậy. Rồi tấm đồng trở ra, kèm theo một giọng nói không cao không thấp: "Không".

Đó là buổi sáng ngày thứ hai, trong xưởng đúc phía sau nhà gác. Xưởng có một lò lửa, một cái bàn thợ dài như một toa tàu, và cả một bức tường toàn ngăn kéo đựng chữ đồng. Ở cuối bàn, sau ô cửa của mình, là người thư ký của cánh cổng. Người thư ký chỉ đọc những tấm đồng, ngoài ra không đọc gì khác. Chỗ nào thiếu một bước thì nói "Không" và gạch một vạch dưới dòng mình dừng lại. Khi không thiếu gì nữa thì nói "Có". Về một chứng minh, chẳng ai nghe được từ người thư ký thêm chữ nào khác. Chỉ khi tấm đồng yêu cầu, người thư ký mới đưa ra một tấm thẻ hoặc làm giúp một phép tính nhỏ, chuyện này ta sẽ gặp sau.

Để tỏ lòng trung thành với người lạ, Oliver thử tiếp câu ĐIỀU NÀY DỄ. Câu ấy cũng bị trả ra.

![Hình 1. Bàn thợ trong xưởng đúc. Bên trái là những gì đang có, bên phải là những gì còn nợ. Người thư ký ngồi sau ô cửa nhỏ.](figs/01-vi.svg)

"Người thư ký là một chương trình máy tính," người gác cổng nói. "Tên chương trình là Lean." Ông bảo người ta dùng Lean để kiểm tra những chứng minh viết bằng ngôn ngữ riêng của chương trình này, và trong ngôn ngữ ấy không có chữ nào nghĩa là "làm ơn". Rồi ông chỉ cho hai bạn hai cái khay trên bàn. Khay thứ nhất đề ĐANG CÓ, trong đó là mọi điều đã cho hoặc đã chứng minh xong. Khay kia đề CÒN NỢ, trong đó là điều vẫn phải chứng minh, gọi là **đích**. Mỗi dòng của một chứng minh bằng đồng làm thay đổi thứ gì đó trong hai khay. Khi khay thứ hai trống thì chứng minh xong.

Khi cầm bút chì đọc một chứng minh, trong đầu ta cũng có hai cái khay như thế, chỉ là chưa ai dán nhãn.

## Trên giấy trước đã

Không ai đúc cả trang mười dòng ngay trong buổi sáng đầu tiên. Người gác cổng đưa cho hai bạn một khẳng định nhỏ để tập tay: nếu $a$ là ước của $b$, và $b$ là ước của $c$, thì $a$ là ước của $c$.

Hai bạn chưa tới lò vội. Hai bạn ngồi xuống với giấy bút, vì chưa có chứng minh thì lấy gì mà dịch. Alice chọn $3$, $12$ và $60$. Số $3$ là ước của $12$, vì $12=3\cdot4$. Số $12$ là ước của $60$, vì $60=12\cdot5$. Thay cái nọ vào cái kia, ta được $60=3\cdot4\cdot5=3\cdot20$. Vậy $3$ là ước của $60$. Con số cho thấy điều đó là $20$, tức là $4\cdot5$. Một số như thế gọi là **vật chứng**: con số chứng tỏ rằng có.

![Hình 2. Năm hộp, mỗi hộp 12 viên, trong mỗi hộp có bốn túi 3 viên. Tất cả là 20 túi 3 viên.](figs/02-vi.svg)

Với mọi số đều làm được như vậy. *Có một số k sao cho b = a · k. Có một số l sao cho c = b · l. Lấy k · l. Khi đó c = b · l = (a · k) · l = a · (k · l).*

## Rồi mới tới đồng

Đây vẫn là chứng minh ấy, trên một tấm đồng. Dấu gạch `∣` đọc là "là ước của", dấu sao là "nhân", còn `ℕ` là tập hợp các số tự nhiên, kể từ số $0$.

```lean
theorem dvd_trans' (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  rcases h1 with ⟨k, hk⟩
  rcases h2 with ⟨l, hl⟩
  use k * l
  rw [hl, hk]
  ring
```

Dòng đầu là khẳng định, vẫn là câu của chúng ta, chỉ xếp theo thứ tự khác. Trước hết là một cái tên. (Cuối tên có một dấu phẩy nhỏ, vì cái tên không có dấu phẩy đã có người dùng rồi.) Sau đó các chữ cái được giới thiệu cùng với loại của mình, đúng ý người gác cổng. Rồi tới hai điều đã cho. Hai điều này cũng có tên, là `h1` và `h2`. Sau dấu hai chấm tiếp theo là điều phải chứng minh. Dấu `:=` nghĩa là "và đây", còn `by` báo rằng chứng minh sẽ được đưa ra từng bước một.

![Hình 3. Dòng đầu của tấm đồng, tháo rời từng phần.](figs/03-vi.svg)

Bây giờ Alice đặt ngón tay lên từng dòng một, còn Oliver nhìn hai cái khay.

| Sau dòng | Vào thêm khay ĐANG CÓ | Trong khay CÒN NỢ |
|---|---|---|
| (lúc đầu) | $a\mid b$ và $b\mid c$ | $a\mid c$ |
| `rcases h1 ...` | một số $k$, và $b=a\cdot k$, thay cho $a\mid b$ | $a\mid c$ |
| `rcases h2 ...` | một số $l$, và $c=b\cdot l$, thay cho $b\mid c$ | $a\mid c$ |
| `use k * l` | không thêm gì | $c=a\cdot(k\cdot l)$ |
| `rw [hl, hk]` | không thêm gì | $a\cdot k\cdot l=a\cdot(k\cdot l)$ |
| `ring` | không thêm gì | trống |

Chữ `rcases` mở một chiếc hộp. Nói $3$ là ước của $12$ tức là nói có một số, ở đây là $4$, sao cho $12=3\cdot4$. Nói $a$ là ước của $b$ cũng vậy: có một số $k$ nào đó sao cho $b=a\cdot k$. Thế là trong hộp có hai thứ, một con số và đẳng thức của nó. Cặp ngoặc nhọn `⟨k, hk⟩` đặt tên cho hai thứ ấy: con số tên là $k$, còn điều $b=a\cdot k$ tên là `hk`. Mở xong thì không còn hộp nữa. Chữ `use` đưa ra vật chứng. Ai nợ một số làm được việc gì đó thì trả bằng một con số, và sau đó chỉ còn nợ phần chứng minh rằng số ấy làm được việc. Chữ `rw` là viết tắt của *rewrite*, nghĩa là viết lại. Chữ này sửa đích, còn khay ĐANG CÓ thì để nguyên: thay vế trái của một đẳng thức bằng vế phải, trước hết thay $c$ bằng $b\cdot l$, rồi thay $b$ bằng $a\cdot k$. Còn lại chỉ là chuyện dấu ngoặc, và `ring` thì thuộc các quy tắc đại số.

Mỗi chữ như thế gọi là một **chiến thuật**, tiếng Anh là *tactic*. Đó là một mệnh lệnh làm thay đổi hai cái khay.

![Hình 4. Năm thời điểm của chứng minh. Trước hết mở những chiếc hộp trong khay ĐANG CÓ, sau đó đích thay đổi, cho tới khi không còn nợ gì.](figs/04-vi.svg)

## Chữ "Không" nghĩa là gì?

Oliver tự tay đúc tấm đồng. Cậu thích mọi thứ theo thứ tự bảng chữ cái, nên ở dòng thứ năm cậu xếp `rw [hk, hl]`. Tấm đồng trở ra với một vạch dưới dòng ấy.

Cậu tin chắc người thư ký nhầm, vì cả hai đẳng thức đều đúng. Đúng thật. Nhưng bây giờ mệnh lệnh đầu tiên lại là: đi vào đích và thay $b$. Lúc ấy đích là $c=a\cdot(k\cdot l)$, trong đó không có $b$ nào. Phải thay $c$ bằng $b\cdot l$ đã, khi ấy mới có $b$ mà thay.

![Hình 5. Vẫn hai đẳng thức ấy, theo hai thứ tự. Ở thứ tự thứ hai, người thư ký đi tìm chữ b lúc chữ b chưa có mặt.](figs/05-vi.svg)

Vậy là khẳng định vẫn đúng từ đầu, còn chữ "Không" chỉ nói về một mệnh lệnh ở một thời điểm. Oliver nhìn vào khay, thấy đích trong khay không giống đích mình tưởng, và đổi chỗ hai miếng đồng. Người thư ký nói "Có", vẫn bằng cái giọng lúc nãy.

::: {.verse}
**Chữ bằng đồng**

| Chữ LÀM ƠN đúc bằng đồng,
|     Đánh cho thật bóng, vẫn "Không" trả về.
| ĐIỀU NÀY DỄ, đúc nặng nề,
|     "Không" thêm lần nữa, chẳng hề nể ai.
|
| Bấy giờ mới đúc thật dài,
|     Từng dòng, từng bước, nợ ai trả dần.
| Khay bên kia trống, chẳng cần
|     LÀM ƠN, vẫn được một lần "Có" ngay.
:::

## Những chữ tự làm lấy

Có vài chiến thuật làm trọn được cả một việc nhỏ. Trên giá cạnh lò có hai chữ như thế, mỗi chữ kèm một ví dụ. Dấu `%` trong đó là số dư của phép chia, chẳng hạn `n % 4` là số dư khi chia $n$ cho $4$. Tấm đồng mở đầu bằng `example`, nghĩa là ví dụ, là một khẳng định không có tên.

```lean
example : ∀ n < 20, n * n % 4 = 0 ∨ n * n % 4 = 1 := by
  decide

example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by
  omega
```

Tấm thứ nhất nói: với mọi $n$ nhỏ hơn $20$, bình phương của $n$ chia cho $4$ thì dư $0$ hoặc dư $1$. (Dấu `∨` là "hoặc".) Chữ `decide` tính hết cả hai mươi trường hợp. Oliver vẫn nhớ mấy đôi tất ướt, nên cậu hỏi thế này có phải lại mắc lỗi hàng đá không. Nếu khẳng định nói về mọi số thì đúng là lỗi ấy. Nhưng khẳng định này chỉ nói về hai mươi số, nên con mương có bờ bên kia, và hai mươi hòn đá là sang tới nơi.

![Hình 6. Hai mươi trường hợp của tấm đồng thứ nhất. Bình phương nào cũng dư 0 hoặc dư 1.](figs/06-vi.svg)

Tấm thứ hai nói về mọi $n$: nếu $n$ chia cho $4$ dư $3$ thì $n$ chia cho $2$ dư $1$. Chữ `omega` tự chứng minh được những điều như vậy, miễn là trong đó chỉ có phép cộng, phép nhân với một số cho sẵn và số dư khi chia cho một số cho sẵn. Gặp một bình phương như $b^2$, `omega` không nhìn vào trong mà coi cả cụm là một số chưa biết. Vì thế từ $4c^2=2b^2$ rút ra $b^2=2c^2$ cũng giống như từ $4x=2y$ rút ra $y=2x$. `omega` tìm chứng minh bằng cách nào thì ở đây ta tạm tin. Còn chứng minh ấy đúng hay sai thì không cần tin suông, vì nó được viết ra thành những bước nhỏ, và người thư ký kiểm tra từng bước.

## Tấm đồng còn nợ

Bây giờ tới mười dòng trên cổng. Người gác cổng chỉ cho hai bạn cách thợ đúc làm việc: trước hết chỉ đúc khẳng định, còn chỗ của chứng minh thì đặt chữ `sorry`, nghĩa là xin lỗi. Người thư ký nhận tấm ấy và treo vào đó một thẻ đỏ, báo rằng còn thiếu một thứ. Như vậy ít ra ta biết khẳng định của mình là một câu mà người thư ký đọc được. Sau đó ta thay món nợ bằng một dòng và một món nợ nhỏ hơn, nhìn vào hai khay, rồi làm tiếp. Hai bạn cứ thế làm đến trưa, bên cạnh là danh sách này.

| Dòng trên cổng | Lời trên giấy | Chữ bằng đồng |
|---|---|---|
| 1 | giả sử, để phản chứng | `by_contra` |
| 2 | bỏ dấu trừ nếu có, lấy $a$ và $b$ tối giản | `rcases` |
| 3, 4 | bình phương phân số, nhân với $b^2$ | `rw` |
| 5 | $a^2$ là hai lần số $b^2$ | `use` |
| 6 | theo bổ đề | `sorry` |
| 7 | có một số $c$ sao cho $a=2c$ | `rcases` |
| 8 | thay $a$ bằng $2c$, nhân ra, chia đôi | `rw`, `ring`, `omega` |
| 9 | lại theo bổ đề | `sorry` |
| 10 | trái với dòng 2 | `omega` |

Danh sách này chỉ là bộ khung của tấm đồng. Cả tấm thì dài quá cho một truyện nên không in ở đây. Nhưng nhìn bộ khung cũng thấy điều chính: câu nào trong bản sạch cũng có một chữ bằng đồng tương ứng, và chỗ trên cổng viết "dễ" thì bây giờ là chữ `sorry`.

Hai bạn cũng có thể đúc luôn cả bổ đề, với những số lẻ và chữ $k$ trong đó. Nhưng lò tắt mất rồi.

## Con đường đã đi

![Hình 7. Trang chữ trên cổng, đang trên đường thành đồng. Còn nợ một lý do, và có hai dòng chờ lý do ấy.](figs/07-vi.svg)

Nợ thì nợ, hai bạn vẫn đẩy tấm đồng mười dòng qua khe. Người thư ký nói "Có" và treo lên đó một thẻ đỏ. Cánh cổng không nhúc nhích. Còn nợ thì cổng chưa mở.

Oliver nhìn cái lò nguội. Bình phương chẵn thì số ấy chẵn: chẳng lẽ hai bạn là những người đầu tiên cần tới điều này? Có phải lý do cũ nào cũng phải đúc lại từ đầu không? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Trạng thái của một chứng minh.** Ở mỗi thời điểm có một danh sách những điều ta đang có, gọi là *ngữ cảnh*, và có một cái *đích*. Mỗi **chiến thuật** làm thay đổi chúng. Chứng minh xong khi không còn đích nào.
>
> **Từ giấy sang Lean.**
>
> 1. "Giả sử, để phản chứng" là `by_contra`.
> 2. "Gọi $k$ là số sao cho ..." là `rcases ... with`. "Lấy số $20$" là `use 20`.
> 3. "Thay một vế bằng vế kia" là `rw`. "Theo đại số" là `ring`. "Cộng lại rồi so sánh" là `omega`.
> 4. "Thử hết các trường hợp" là `decide`. Chữ này chỉ chứng minh được khẳng định có hữu hạn trường hợp.
>
> **Thứ tự làm việc.** Viết chứng minh trên giấy. Đúc khẳng định với chữ `sorry`. Thay dần món nợ bằng từng dòng, và sau mỗi dòng thì đọc đích.

Cách đọc các ký hiệu: $a\mid b$ đọc là "$a$ là ước của $b$", nghĩa là có một số tự nhiên $k$ sao cho $b=a\cdot k$. Trong Lean, `h : a ∣ b` nói rằng `h` là tên của điều "$a$ là ước của $b$".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ngữ cảnh và đích | Hai cái khay, ĐANG CÓ và CÒN NỢ | Ở dòng nào cũng biết mình đang đứng đâu |
| Chiến thuật | Mệnh lệnh làm thay đổi hai khay | Một bước trên giấy, viết cho người đọc không biết tưởng tượng |
| Chữ "Không" | Một vạch dưới một dòng | Xem lúc ấy đích nào đang nằm trong khay |
| `sorry` | Tấm đồng treo thẻ đỏ | Để ngỏ chỗ thiếu cho mọi người thấy, sau này điền |
| `decide` | Hai mươi hòn đá và một bờ bên kia | Chứng minh bằng cách thử, khi các trường hợp có lúc hết |

## Thử nghĩ xem

1. Trong tấm đồng của $a\mid c$, hãy cho $a=3$, $b=12$, $c=60$. Khi đó $k$ và $l$ là những số nào, và sau dòng `use k * l` thì đích nói gì?
2. Bạn đang nợ: "Có một số tự nhiên $n$ sao cho $n\cdot n=49$." Chiến thuật nào đi trước, và sau đó bạn còn nợ gì?
3. Chữ `decide` có chứng minh được rằng bình phương của mọi số tự nhiên chia cho $4$ đều dư $0$ hoặc dư $1$ không? Nếu không, trên giấy bạn chứng minh thế nào?

::: {.answers}
**Lời giải.** 1. $k=4$, vì $12=3\cdot4$, và $l=5$, vì $60=12\cdot5$. Đích nói $60=3\cdot(4\cdot5)$. 2. `use 7`. Sau đó bạn còn nợ $7\cdot7=49$. 3. Không, vì có vô số trường hợp. Trên giấy chỉ cần chia làm hai loại. Số chẵn là $2k$, bình phương là $4k^2$, dư $0$. Số lẻ là $2k+1$, bình phương là $4k^2+4k+1=4(k^2+k)+1$, dư $1$.
:::

## Ghi chú lịch sử

**Ngôn ngữ cho một người đọc không biết nể.** Năm 1968, nhà toán học Hà Lan Nicolaas Govert de Bruijn công bố công trình về việc tự động hóa toán học. Năm 1973 ông viết tiếp một bài dài 63 trang, nhan đề "AUTOMATH, a language for mathematics" (AUTOMATH, một ngôn ngữ cho toán học). Quy tắc của ngôn ngữ này chính xác đến mức máy tính kiểm tra được một văn bản viết theo đó. Có một điểm AUTOMATH còn nghiêm hơn xưởng đúc trong truyện, nơi một khẳng định được phép nằm trên bàn ít lâu với tấm thẻ đỏ: trong AUTOMATH, nêu một định lý khi chưa dựng xong chứng minh là sai quy tắc. Tác giả cho rằng nhiều phần đáng kể của toán học viết được theo cách ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, MacTutor History of Mathematics, "Nicolaas Govert de Bruijn".*
