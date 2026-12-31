---
title: Người thư ký và những bậc tối
form: 2
quote: "Ô cửa này chỉ nhận giấy tờ. Bánh mì, lời xin lỗi và đèn dầu, chúng tôi không biết dùng vào việc gì."
by: "Giấy dán bên cạnh ô cửa"
---

Người thư ký có một con dấu, một hộp mực, và không có ý kiến gì.

Anh ngồi dưới chân cầu thang, sau một ô cửa nhỏ có song sắt, và đọc những gì người ta đẩy qua khe. Anh đọc từng dòng từ trái sang phải, mỗi giây một dòng. Đọc xong, anh nói *được* nếu điều ghi trên giấy suy ra được, từng bước một, từ những gì người ta đưa vào, còn không thì anh nói *không được*. Vì sao không được thì anh không nói. Người dưới thung lũng muốn có một tờ giấy mang con dấu của người thư ký, trên đó ghi: *Đèn nào cũng cháy.*

![Hình 1. Ô cửa dưới chân cầu thang và thứ mà Oliver đem đến.](figs/01-vi.svg)

Oliver đã thức cả đêm để viết. Cậu đẩy qua song sắt một cuộn giấy, trong đó ghi: đèn số $0$ cháy, đèn số $1$ cháy, đèn số $2$ cháy, cứ thế cho đến đèn số $299$. Tất cả là $300$ dòng. Người thư ký đọc năm phút. "Không được," anh nói.

Oliver quay lại với $1000$ dòng. Người thư ký đọc gần mười bảy phút. "Không được." *Dòng nào trong cuộn giấy cũng đúng. Vậy người thư ký thấy thiếu cái gì?*

Thiếu đèn số $1000$, vì cuộn giấy dừng ở số $999$. Cuộn khác thì sẽ thiếu đèn khác. Cuộn giấy nào cũng hữu hạn, mà điều cần nói lại là về tất cả các ngọn đèn. Một cái máy đọc nhanh đến mấy cũng không xem hết được mọi trường hợp. Nó cũng không cần xem hết.

Gỡ được chỗ này là nhờ **quy nạp**, tức là hai điều nhỏ ở mục 7.1. Alice bèn lấy hai mảnh giấy. Trên mảnh thứ nhất cô bé viết: *Đèn số $0$ cháy.* Trên mảnh còn lại: *Nếu đèn số $k$ cháy thì đèn số $k+1$ cháy, với $k$ là số nào cũng vậy.* Mảnh đầu là việc ông giữ đèn đã làm với que diêm. Mảnh sau là việc của cánh tay đồng. Để đỡ tốn giấy, Oliver cầm riêng mảnh thứ hai đẩy qua ô cửa. Người thư ký nói không được, và lần này cả hai bạn đều biết còn thiếu gì. Alice bèn đẩy vào cả hai mảnh.

| Thứ được đẩy qua ô cửa | Số dòng | Trả lời | Còn thiếu gì |
|---|---:|---|---|
| cuộn giấy cho các đèn từ $0$ đến $299$ | $300$ | không được | đèn số $300$ và mọi đèn sau đó |
| cuộn giấy cho các đèn từ $0$ đến $999$ | $1000$ | không được | đèn số $1000$ và mọi đèn sau đó |
| chỉ có mảnh giấy với chữ "nếu" | $1$ | không được | người thắp ngọn đèn đầu tiên |
| cả hai mảnh giấy | $2$ | được | không thiếu gì |

Hai giây sau thì con dấu đóng xuống. Người dưới thung lũng hơi thất vọng. Họ cứ tưởng giấy nói về mọi ngọn đèn trên đời thì phải dài hơn.

::: {.verse}
**Trước ô cửa**

| Cuộn kia ghi đủ nghìn dòng,
| Dòng nào cũng đúng mà không được gì.
| Hai tờ giấy nhỏ gửi đi:
| Que diêm một mảnh, "nếu thì" mảnh sau.
| Hai dòng đọc chẳng bao lâu,
| Thang không có cuối, đèn đâu cũng hồng.
:::

## Người thư ký biết các số bằng cách nào

Vì sao với người thư ký chỉ cần hai mảnh giấy là đủ? Trong ngăn kéo của anh có một tấm thẻ, ghi rõ số tự nhiên là gì. Người thư ký là một chương trình máy tính tên là Lean. Thứ được đẩy qua ô cửa của nó là mã, nên từ đây mỗi mảnh giấy là mấy dòng chữ gõ vào máy. Các từ trong đó lấy từ tiếng Anh. Đây đúng là tấm thẻ của Lean:

```lean
inductive Nat where
  | zero : Nat
  | succ (n : Nat) : Nat
```

`Nat` là tên gọi của các số tự nhiên. Mỗi dòng bắt đầu bằng `|` là một cách làm ra một số. Dòng trên nói: `zero`, tức là số $0$, là một số tự nhiên. Dòng dưới nói: nếu `n` là một số tự nhiên thì `succ n` cũng vậy. Chữ `succ` viết tắt từ *successor*, nghĩa là số liền sau. Chữ `inductive` (quy nạp) ở đầu thêm vào điều quan trọng nhất: *ngoài ra không còn số nào khác.* Vậy với người thư ký, $2$ là số liền sau của số liền sau của số $0$.

![Hình 2. Số 3 của người thư ký: một số 0 nằm trong ba lớp phong bì. Không có cách nào khác để làm ra một số tự nhiên.](figs/02-vi.svg)

Bây giờ ta thấy hai mảnh giấy từ đâu mà có. Nếu chỉ có hai cách làm ra các số thì một điều nói về mọi số cần một lý do cho mỗi cách: một lý do cho số $0$, và một lý do đi từ `n` sang số liền sau. Cái gì không đến được bằng cả hai cách, như những bậc lẻ một nửa trên cầu thang thứ hai ở mục 7.1, thì không có trong ngăn kéo ấy. Người thư ký không học riêng một mẹo nào cho quy nạp. Quy nạp ở ngay trong tấm thẻ mà ra.

## Dầu cho tất cả các ngọn đèn

Ông giữ đèn cũng có việc riêng cần nhờ. Đèn càng ở cao thì gió càng mạnh, nên đèn số $n$ được rót thêm $n$ thìa dầu. Vậy tất cả các đèn từ số $0$ đến số $n$ cần thêm bao nhiêu thìa? Mục 7.2 đã có câu trả lời, $\frac{n(n+1)}2$. Ông muốn câu trả lời ấy có đóng dấu, vì dầu thì đắt.

Trước hết người thư ký phải biết tổng ấy là cái gì. Đây là một quy tắc tự gọi tên mình, như ở mục 7.5:

```lean
def sumTo : ℕ → ℕ
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

#eval sumTo 100   -- 5050
```

`ℕ` là cách viết ngắn của `Nat`, còn `def` (định nghĩa) báo rằng ở đây có một cái tên mới. Tên ấy là `sumTo`, nghĩa là tổng đến. Dòng đầu nói rằng `sumTo` nhận một số tự nhiên và cho ra một số tự nhiên. Ở hai dòng dưới, cái đứng trước mũi tên `=>` là thứ bỏ vào, cái đứng sau là thứ lấy ra. Đó là tờ giấy ở đáy và quy tắc: ở $0$ thì tổng là $0$, còn ở $n+1$ thì tổng bằng tổng đến $n$, cộng thêm $n+1$. Ở đây `0` là một cách viết khác của `zero`, và `n + 1` là một cách viết khác của `succ n`. Viết `#eval` là để bảo người thư ký tính. Phần đứng sau hai vạch nhỏ là lời ghi chú cho người đọc, còn anh thì bỏ qua.

Giá trị ở $100$ chỉ là một trường hợp. Muốn nói về mọi $n$ thì cần một chứng minh, và đây là toàn bộ chứng minh ấy. *Trước khi đọc tiếp, bạn hãy tìm hai mảnh giấy. Dòng nào là que diêm, dòng nào là cánh tay đồng?*

```lean
theorem two_mul_sumTo (n : ℕ) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    rw [sumTo, mul_add, ih]
    ring
```

Dòng đầu mở bằng chữ `theorem` (định lý). Sau cái tên và dấu hai chấm, nó ghi điều cần chứng minh: hai lần tổng bằng $n(n+1)$. Phải nói "hai lần" vì các số tự nhiên của người thư ký không có nửa, và $\frac52$ thì anh làm tròn xuống thành $2$. Sau chữ `by` (bằng cách) là chứng minh. Dòng có chữ `induction` đòi hai mảnh giấy, và hai mảnh ấy có ngay ở dưới, mang đúng tên như trên tấm thẻ.

Mảnh `zero` là que diêm. Chữ `rfl` có nghĩa là: tính cả hai vế rồi xem có giống nhau không. Ở đây hai vế là $2\cdot0$ và $0\cdot(0+1)$, cả hai đều là $0$.

Mảnh `succ` là cánh tay đồng. Ta được cho một số `k`, và được cho cả vế "nếu". Vế này mang tên `ih`, viết tắt từ *induction hypothesis*, tức là giả thiết quy nạp: hai lần tổng đến $k$ bằng $k(k+1)$. Từ đó ta phải suy ra điều cần chứng minh cho $k+1$. Chữ `rw` viết tắt từ *rewrite*, nghĩa là viết lại, và ở đây việc ấy được làm ba lần. Lần đầu dùng quy tắc của `sumTo`, lần sau dùng `mul_add`, tên của quy tắc $a(b+c)=ab+ac$, rồi đến `ih`. Cuối cùng là `ring`, lo các phép biến đổi cộng và nhân đã học ở môn đại số.

![Hình 3. Việc của dòng có chữ induction. Một điều cần chứng minh thành hai mảnh giấy, một cho que diêm và một cho cánh tay đồng. S(n) là cách viết ngắn của tổng đến n.](figs/03-vi.svg)

| Dùng gì | Làm gì với vế trái | Vế trái sau đó |
|---|---|---|
| lúc đầu | | $2\cdot\text{sumTo}(k+1)$ |
| `sumTo` | dùng quy tắc của tổng | $2\cdot(\text{sumTo}(k)+(k+1))$ |
| `mul_add` | mở dấu ngoặc | $2\cdot\text{sumTo}(k)+2(k+1)$ |
| `ih` | dùng vế "nếu" | $k(k+1)+2(k+1)$ |
| `ring` | so với $(k+1)(k+2)$ | hai vế bằng nhau |

![Hình 4. Cánh tay đồng khi k = 3. Hai cầu thang bằng nhau ghép thành 3 nhân 4. Thêm cho mỗi bên một cột thì thành 4 nhân 5. Bức tường này nằm nghiêng: ở mục 7.2 thì nó rộng 4 và cao 5.](figs/04-vi.svg)

Với $k=3$, dòng áp chót là $12+8=20$, và $4\cdot5=20$. Hình vẽ cho thấy trường hợp này, còn mảnh giấy thì nói cho mọi $k$. Người thư ký đọc sáu giây, mỗi dòng một giây, rồi nói được.

::: {.verse}
**Điều người thư ký không nói**

| Chẳng chê cũng chẳng khen,
| Anh đọc từng dòng chữ.
| Đúng thì đóng dấu lên,
| Rồi không nói gì nữa.
|
| Dấu đóng theo chữ ghi,
| Đâu theo ý trong đầu.
| Trước khi cất giấy đi,
| Hãy đọc kỹ từng câu.
:::

## Con dấu nói điều gì

*Một câu hỏi cho bạn trước khi ông giữ đèn đi mua dầu: nếu trong quy tắc của tổng có một chỗ viết nhầm thì sao?*

Oliver chép lại quy tắc cho người bán dầu. Vì vội, ở dòng cuối cậu cộng $n$, trong khi phải cộng $n+1$. Đây vẫn là một quy tắc có đáy và có đường đi xuống, nên người thư ký không phản đối gì. Quy tắc ấy cho $0,0,1,3,6$ chứ không cho $0,1,3,6,10$. Với quy tắc ấy cũng có một công thức và một chứng minh, và người thư ký sẽ đóng dấu mà lương tâm không áy náy chút nào.

![Hình 5. Số thìa dầu rót thêm cho các đèn từ 0 đến 4. Bên trái là quy tắc đúng, bên phải là bản chép của Oliver, trong đó từ đèn số 1 trở đi đèn nào cũng bị bớt một thìa.](figs/05-vi.svg)

Theo bản chép của cậu thì tổng đến $100$ là $4950$. Thiếu mất $100$ thìa, mỗi đèn từ số $1$ đến số $100$ thiếu một thìa. Đêm nào gió to thì đèn nào trong số ấy cũng tắt sớm, mà vẫn có dấu đóng đàng hoàng.

Người thư ký kiểm tra xem điều đã viết có được suy ra đúng cách không. Còn điều ấy có đúng ý ta không thì anh không xét. Cánh tay đồng có cong xuống khi nóng lên hay không thì anh cũng không thể biết. Việc ấy phải có người vác thang lên xem. Cũng như vậy, ta tạm tin rằng bản thân chương trình không có lỗi. Phần làm việc kiểm tra trong chương trình ấy nhỏ thôi, và đã có nhiều người xem kỹ.

Trên đường về, Oliver bảo rằng cậu thích một người thư ký như thế hơn mười người bạn thông minh. Người thư ký không biết mệt, và không nói "được" vì lịch sự. Alice thì bảo cô mừng vì có chữ "được", nhưng chữ ấy không cho cô biết vì sao đèn cháy. Điều đó cô biết nhờ hai mảnh giấy, và cô vẫn giữ chúng trong túi áo. Hai bạn không thống nhất được ai đúng. Ông giữ đèn thì bảo rằng ông cần cả hai.

## Con đường đã đi

![Hình 6. Cái gì dựa vào cái gì. Người thư ký chịu trách nhiệm về bên trái. Còn bên phải thì phải có người đọc và có người đi xem.](figs/06-vi.svg)

Tờ giấy bây giờ treo ở chân cầu thang, và chẳng còn ai hỏi về đèn số $1000$ nữa. Chỉ có ông giữ đèn là bắt đầu nghịch mấy cánh tay đồng. Ông uốn vài cánh tay cho chúng vươn qua ngọn kế, đến ngọn cách hai bậc hoặc cách ba bậc. Khi ấy những đèn nào cháy, và ông cần bao nhiêu que diêm? Chuyện đó có thể thử ngay trên bàn bếp.

## Bí mật toán học

> **Số tự nhiên trong Lean.** `zero` là một số tự nhiên, nếu `n` là số tự nhiên thì `succ n` cũng vậy, và ngoài ra không còn số nào khác.
>
> **Quy nạp.** Muốn chứng minh $P(n)$ cho mọi $n$, ta đưa ra hai chứng minh: một chứng minh của $P(0)$, và một cách làm ra chứng minh của $P(k+1)$ từ một số $k$ cùng với $P(k)$.
>
> **Tổng.** Với $S(0)=0$ và $S(n+1)=S(n)+(n+1)$, ta có với mọi số tự nhiên $n$
> $$2\cdot S(n)=n(n+1).$$

$P(n)$ đọc là "P của n" và thay cho một điều nói về số $n$, ở đây là $2\cdot S(n)=n(n+1)$. Trong mấy dòng Lean, $S$ mang tên `sumTo`. Chứng minh còn lại giống như một cái máy: bỏ vào đó $k$ và chứng minh cho $k$ thì lấy ra được chứng minh cho $k+1$. Người thư ký kiểm tra cái máy ấy một lần, và không bao giờ cần cho nó chạy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Kiểm tra hữu hạn cho một điều vô hạn | Cuộn giấy nào cũng quá ngắn, hai mảnh giấy thì đủ | Biết chứng minh có ích ở chỗ nào |
| Số được làm ra bằng hai cách | Một số $0$ trong các lớp phong bì | Quy nạp từ đó mà ra |
| `zero` và `succ` | Que diêm và cánh tay đồng | Hai phần của mọi chứng minh loại này |
| `ih` | Chữ "nếu" | Được dùng, nhưng chỉ trong bước quy nạp |
| `rfl`, `rw`, `ring` | Tính, viết lại, biến đổi đại số | Đọc được một chứng minh trong Lean |
| "Được" nghĩa là suy ra đúng | Con dấu trên một quy tắc viết nhầm | Nhớ tự mình đọc lại điều được chứng minh |

## Thử nghĩ xem

1. Oliver muốn bỏ dòng có chữ `zero`, vì "$0=0$ thì trẻ con cũng biết". Người thư ký sẽ nói gì, và chuyện này giống bữa tối nào ở mục 7.1?
2. Tổng của $n$ số lẻ đầu tiên là $n^2$. Hai mảnh giấy ở đây là gì? Trong bước quy nạp, `ring` cần quy tắc đại số nào đã học?
3. Ông giữ đèn đọc trên một tờ giấy có đóng dấu: *Nếu mọi đèn từ số $0$ đến số $n$ đều đầy dầu thì đèn số $0$ đầy dầu.* Ông mừng vì mọi đèn của mình đều đầy. Ông đã đọc nhầm điều gì?

::: {.answers}
**Lời giải.** 1. Người thư ký sẽ nói không được, vì một trong hai cách làm ra số chưa có lý do. Đó là bữa tối trong bóng đêm: cánh tay nào cũng tốt, mà chẳng ai thắp đèn số $0$. 2. Mảnh đầu: không có số nào thì tổng là $0$, và $0^2=0$. Mảnh sau: nếu $k$ số lẻ đầu tiên có tổng $k^2$ thì cộng thêm số lẻ liền sau là $2k+1$, ta được $k^2+2k+1$. Quy tắc cần dùng là $k^2+2k+1=(k+1)^2$. 3. Câu ấy có chữ "nếu". Nó không hề nói các đèn có đầy dầu hay không. Con dấu chỉ bảo đảm lối đi từ "nếu" đến "thì", mà lối đi này cũng chẳng đáng giá bao nhiêu.
:::

## Ghi chú lịch sử

**Một trò chơi với các con số.** Trên mạng có một trò chơi, ở đó người chơi dựng lên các số tự nhiên bằng chính chương trình này. Trò chơi có tên là *Natural Number Game*. Trang đầu ghi tác giả là Kevin Buzzard và Jon Eugster, còn bản đầu tiên có thêm tên Mohammad Pedramfar. Ta bắt đầu với gần như hai bàn tay trắng. Mục tiêu đầu tiên là chứng minh $2+2=4$, mục tiêu sau đó là $x+y=y+x$. Muốn làm được điều sau thì cần quy nạp, vì đó là điều nói về mọi số. Người chơi viết một dòng, chương trình trả lời ngay. Đó là một ô cửa mở cả ngày lẫn đêm.

*Nguồn: trang đầu của "Natural Number Game", leanprover-community, kho NNG4 trên GitHub.*

**Tấm thẻ năm 1889.** Năm 1889, nhà toán học Ý Giuseppe Peano in một cuốn sách mỏng, trong đó ông ghi lại bằng tiếng La-tinh số tự nhiên là gì. Ông bắt đầu từ số $1$, về sau mới nhận thêm số $0$. Số nào cũng có một số liền sau. Số đầu tiên không đứng sau số nào, và hai số có cùng số liền sau thì bằng nhau. Cuối cùng là điều này: tập hợp nào chứa số đầu tiên, và hễ chứa một số thì chứa cả số liền sau, thì chứa tất cả các số. Đó là tấm thẻ trong ngăn kéo của người thư ký, có dòng "ngoài ra không còn số nào khác" ở cuối.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics Archive.*
