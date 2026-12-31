---
title: Điều không ai hỏi người thư ký
form: 2
quote: "Chúng tôi xây đúng y như bản vẽ. Có điều đó là bản vẽ của nhà bên cạnh."
by: "Một người thợ xây ở Vương quốc Vì Sao"
---

Then cửa thứ hai không có ổ khóa, cũng chẳng có lỗ khóa. Bên cạnh then treo một tấm bảng nhỏ, trên bảng có một dòng để trống, và dưới dòng ấy ghi: *Tôi đã đọc khẳng định này, và đây đúng là điều chúng tôi muốn nói.*

"Then thứ nhất là phần của người thư ký," người gác cổng nói. "Then này là phần của một con người." Phải có người ký tên vào bảng, ông giải thích, còn ông thì không ký được. Ông đã đọc không biết bao nhiêu khẳng định trong đời, nhưng ông không có tên để mà viết vào đó.

Oliver đã cầm sẵn bút chì trong tay. Rồi cậu nhìn dòng trống, nhớ tới một cuốn sổ nhỏ có cả cột dài toàn những "nửa phút", và đặt bút xuống. Lúc ấy là chiều tối ngày thứ hai, trời còn đủ sáng để đọc. "Mà người thư ký nói 'Có' *với điều gì* mới được chứ?" Oliver hỏi.

![Hình 1. Then thứ nhất đã mở. Then thứ hai đợi một người đã đọc khẳng định.](figs/01-vi.svg)

## Người thư ký không đọc nhan đề

Việc người thư ký đã làm, cả hai bạn đều không làm nổi. Người thư ký đi theo từng bước một, xuống tận các quy tắc logic, các định nghĩa và các tiên đề, không mệt, cũng không nể nang ai. Không trường hợp nào lọt qua được. Đã nói "Có" thì khẳng định trên tấm đồng đúng là suy ra được. Tiên đề và người thư ký đáng tin đến đâu thì điều ấy đáng tin đến đấy.

Nhưng khẳng định nào? Oliver thú nhận rằng buổi sáng, lúc lò còn cháy, cậu có đúc riêng một tấm để đỡ mất thì giờ. Cậu nhớ trong câu ấy có một số $2$ nho nhỏ ở đâu đó. Thế là cậu đặt lên đầu tấm đồng nhan đề KHÔNG PHÂN SỐ NÀO CÓ BÌNH PHƯƠNG BẰNG 2, còn bên dưới là khẳng định: không có phân số $q$ nào để $q=2\cdot q$.

Người thư ký nói "Không". Oliver giận lắm, cho tới khi cậu thử số $0$, vì $0=2\cdot0$. Cậu bèn thêm rằng $q$ khác $0$, và người thư ký nói "Có". Lần này người thư ký đúng. Nếu $q=2\cdot q$ thì bớt $q$ ở cả hai vế, còn lại $0=q$. Ngoài số $0$ ra không phân số nào làm được. Tấm đồng không có lỗi nào, chỉ là chẳng dính dáng gì tới nhan đề của mình.

![Hình 2. Tấm đồng của Oliver. Người thư ký đọc phần nằm dưới nhan đề.](figs/02-vi.svg)

| Người thư ký kiểm tra | Không ai hỏi người thư ký |
|---|---|
| bước nào cũng suy ra được | vì sao ta muốn đi tới đó |
| không thiếu trường hợp nào | khẳng định có đúng là điều ghi ở nhan đề không |
| chữ cái nào cũng đã được giới thiệu | cùng một chữ, ta và tấm đồng có hiểu giống nhau không |
| không điều kiện nào còn nợ | trên đời có gì thỏa mãn các điều kiện ấy không |

Những điều ở cột bên phải không có trên tấm đồng, nên người thư ký không nói gì về chúng.

## Bức tường treo những tấm đồng đúng

"Cậu không phải người duy nhất đâu," người gác cổng nói. Trên bức tường nhà gác còn vương chút nắng cuối ngày, có treo một hàng tấm đồng. Người thư ký không tìm thấy lỗi trên tấm nào, vậy mà tấm nào cũng từng làm người đọc hiểu nhầm. Có bốn cách để rơi vào cảnh ấy.

**Nói quá ít.** Tấm thứ nhất mang một cái tên rất kêu, nghĩa là "có vô số số nguyên tố".

```lean
theorem infinitely_many_primes : ∃ p : ℕ, p.Prime := ⟨2, Nat.prime_two⟩
```

Dấu `∃` đọc là "tồn tại", tức là "có". Vậy tấm đồng nói: có một số nguyên tố. Trong chứng minh, cặp ngoặc nhọn đóng một chiếc hộp: bỏ vào đó số $2$ và tấm thẻ nói rằng $2$ là số nguyên tố. Người thư ký nói "Có". Còn nói các số nguyên tố không bao giờ hết lại là một khẳng định khác hẳn: với mọi $n$ đều có một số nguyên tố lớn hơn $n$. Cái tên hứa điều ấy, mà người thư ký thì không đọc tên.

![Hình 3. Bên trên là điều tấm đồng thứ nhất nói. Bên dưới là điều cái tên hứa: sau số nào cũng còn một số nguyên tố.](figs/03-vi.svg)

**Điều kiện không gì thỏa mãn được.** Tấm thứ hai chứng minh rằng một số bằng $100$, mà chỉ tốn đúng một chữ.

```lean
theorem no_such_n (n : ℕ) (h1 : n < 3) (h2 : 5 < n) : n = 100 := by
  omega
```

Nếu $n$ nhỏ hơn $3$ và lớn hơn $5$ thì $n=100$. Câu này đúng theo kiểu câu "con voi nào của tôi cũng biết bay", trong khi tôi chẳng nuôi con voi nào. Không ai dắt tới được một con voi của tôi mà không biết bay. Cũng vậy, không ai đưa ra được một số $n$ thỏa mãn cả hai điều kiện mà lại khác $100$. Vậy trước khi thán phục một định lý, hãy tìm lấy một thứ thỏa mãn tất cả các điều kiện của định lý ấy.

![Hình 4. Hai điều kiện của tấm đồng thứ hai. Không số nào thuộc cả hai phần.](figs/04-vi.svg)

**Ký hiệu mang nghĩa khác.** Tấm thứ ba không chứng minh gì. Mệnh lệnh `#eval` nhờ người thư ký làm một phép tính, và câu trả lời ghi sau hai dấu gạch.

```lean
#eval (2 : ℕ) - 5      -- 0
#eval (7 : ℕ) / 2      -- 3
#eval (1 : ℚ) / 0      -- 0
```

Alice tưởng người thư ký lẫn rồi. Nhưng trong ngôn ngữ ấy, các phép tính này phải trả lời cho mọi cặp số, nên phải có người định trước xem trả lời thế nào.

| Câu hỏi | Trên giấy | Quy ước trên tấm đồng |
|---|---|---|
| $2-5$, với các số tự nhiên | không trừ được | dừng ở số $0$ |
| $7$ chia cho $2$, với các số tự nhiên | không ra số tự nhiên | $3$, bỏ phần dư |
| $1$ chia cho $0$ | không được phép | $0$ |

Ai biết trước quy ước thì chẳng sao cả. Lấy $2$, trừ đi $5$, rồi cộng $5$. Theo quy ước này, kết quả là $0+5=5$, không phải $2$. Vậy ở đây khẳng định $a-b+b=a$ là sai, trừ khi ta đòi thêm $b\le a$. Chỗ nào trong khẳng định có dấu trừ hay phép chia, hãy thử những trường hợp mà trên giấy bị cấm.

**Chữ mang định nghĩa khác.** Trên tấm thứ tư, có người giảng cho người thư ký số nguyên tố là gì: *số chỉ có ước là 1 và chính số đó.* Ai cũng nói như vậy. Alice đem thử với những số nhỏ nhất.

![Hình 5. Định nghĩa của tấm thứ tư, thử với các số từ 0 đến 5. Ở số 1, định nghĩa ấy nói khác điều ta muốn nói.](figs/05-vi.svg)

Số $0$ bị loại, vì số nào cũng là ước của $0$, nên $0$ còn nhiều ước khác, chẳng hạn $5$. Số $1$ chỉ có một ước là $1$, vừa là $1$, vừa là chính số đó. Thế là số $1$ lọt vào. Nhưng $1$ không phải số nguyên tố. Chương 9 đòi số ấy ít nhất phải là $2$, còn tấm thứ tư quên không nói. Từ chỗ đó trở đi, định lý nào trên tấm đồng ấy cũng nói về một họ số hơi khác.

::: {.verse}
**Người thư ký và tôi**

| Từng dòng người ấy đi qua,
|     Không quên một bước, chẳng tha chỗ nào.
| Câu tôi viết chệch ra sao,
|     Người kia vẫn "Có", đời nào hỏi tôi.
|
| Việc ai nấy giữ, vậy thôi:
|     Bước, người soát kỹ; câu, tôi đọc dò.
| Đọc xong chữ cuối, hết lo,
|     Ký tên tôi xuống, cổng to mở rồi.
:::

## Hỏi thêm một câu về nợ

Trước khi hai bạn đọc tấm đồng của mình, người gác cổng bảo hãy hỏi thêm một câu. Tấm đồng nào cũng có thể giấu một món nợ ở tít bên dưới, trong bổ đề của một bổ đề. Mệnh lệnh `#print axioms` đi xuống tận đáy và liệt kê xem một định lý tựa vào những gì. Ở đâu đó mà có dùng chữ `sorry` thì chữ ấy sẽ hiện ra trong danh sách. Chuyện này quan trọng, vì có `sorry` thì cái gì cũng được nhận, kể cả câu "với mọi $n$ đều có $n\cdot n=n+n$", một câu đúng với $0$ và $2$ nhưng sai với $1$. Danh sách không có nợ thì chỉ gồm các tiên đề, tức là mấy câu mà thư viện đặt ở điểm xuất phát và không chứng minh. Một câu trong số đó nói rằng hai khẳng định thay được cho nhau, nếu từ câu này suy ra câu kia và ngược lại. Danh sách của hai bạn không có món nợ nào.

## Từng chữ một

Bây giờ thì hai bạn đọc. Gạt hết chỗ đồng kia sang bên, khẳng định của cánh cổng chỉ còn một dòng: *không có phân số q nào để q · q = 2.*

Alice nghĩ ra cách đọc một câu mà mình tưởng đã thuộc. Thay một chữ, rồi xem có gì khác đi. Nếu không có gì khác thì hoặc chữ ấy vô ích, hoặc ta chưa hiểu chữ ấy.

| Lấy chữ này | thay bằng | Khi đó khẳng định |
|---|---|---|
| **không có** | có một | sai. Đó là điều người lạ giả sử ở dòng 1 |
| **phân số** | số tự nhiên | đúng, nhưng nói ít hơn. $1\cdot1=1$, $2\cdot2=4$, mà ở giữa không còn số nào |
| **phân số** | độ dài | sai. Đường chéo của hình vuông cạnh $1$ có bình phương bằng $2$ |
| $q\cdot q$ | $2\cdot q$ | sai, vì $2\cdot1=2$ |
| $2$ | $4$ | sai, vì $2\cdot2=4$ |

![Hình 6. Khẳng định, và những chữ có thể đứng vào đó. Mỗi lần thay là thành một khẳng định khác.](figs/06-vi.svg)

"Thế còn những phân số có dấu trừ?" Oliver hỏi.

Cậu im lặng lâu đến mức ai cũng quay lại nhìn. Dòng chữ đồng nói về mọi phân số, cậu bảo, tức là nói cả về $-\frac75$. Có đúng là hai bạn muốn nói cả những số ấy không? Trang phấn trên cổng lấy hai số tự nhiên $a$ và $b$, và không có chữ nào nhắc tới dấu trừ.

Đúng là hai bạn muốn nói cả những số ấy. Trừ nhân trừ thành cộng, nên $-\frac75$ có cùng bình phương với $\frac75$, và với mọi $q$ đều có $(-q)\cdot(-q)=q\cdot q$. Nếu một phân số có dấu trừ mà bình phương bằng $2$, thì bỏ dấu trừ đi, phân số ấy cũng có bình phương bằng $2$. Đó chính là bước mà Alice đã ghi bên lề, cạnh dòng 2, từ buổi sáng đầu tiên. Từ đấy bước này đi vào bản sạch, rồi vào tấm đồng. Thiếu nó thì tấm đồng còn sót một trường hợp, và người thư ký đã nói "Không". Riêng trang phấn thì đến giờ vẫn để người đọc tự hỏi lấy.

Rồi Oliver đọc dòng ấy lần thứ ba, môi mấp máy theo từng chữ. Trời gần tối hẳn cậu mới cầm lấy bút chì. Cậu viết tên mình, và Alice viết tên cô bên cạnh.

## Con đường đã đi

![Hình 7. Hai thứ giữ cho cổng mở. Một là phần việc của người thư ký, một là phần việc của người đọc.](figs/07-vi.svg)

Then thứ hai lui vào êm đến nỗi nhờ con mèo bước qua hai bạn mới biết. Cánh cổng gỗ sồi đen, cao bằng cả ngôi nhà, chỉ cần một tay đẩy nhẹ là mở.

Oliver viết *cảm ơn* lên một mảnh giấy rồi chạy vòng ra ô cửa nhỏ. Cậu nghe người thư ký nói "Không", và quay lại, vẻ rất mãn nguyện. Người gác cổng mở cuốn sổ nhỏ. Ông ghi *hai ngày*, và lần đầu tiên ông có hai cái tên để ghi bên cạnh.

Ba người đứng giữa cánh cổng mở và nhìn sang mặt bên kia. Mặt ấy cũng đen, cũng cao như mặt trước, nhưng không có lấy một chữ. Trong rãnh gỗ có một viên phấn mới. Ai sẽ viết lên đó, và viết gì? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Chữ "Có" nghĩa là gì.** Khẳng định, đúng y như đang viết, suy ra được từ các quy tắc logic, các định nghĩa và các tiên đề.
>
> **Chữ "Có" không có nghĩa là gì.** Không có nghĩa rằng đó là khẳng định mà ta nghĩ trong đầu. Chứng minh đúng rồi, khẳng định vẫn có thể mắc bốn lỗi:
>
> 1. Nói ít hơn cái tên của mình.
> 2. Các điều kiện không thể cùng thỏa mãn.
> 3. Một ký hiệu mang nghĩa khác trên giấy, như $2-5=0$ trong $\mathbb N$.
> 4. Một định nghĩa mang nghĩa khác điều ta định nói.
>
> **Người đọc làm gì.** Hỏi xem có nợ giấu không. Đọc khẳng định từng chữ. Thử khẳng định và từng định nghĩa với những trường hợp nhỏ. Tìm một ví dụ thỏa mãn mọi điều kiện.
>
> **Khẳng định của cánh cổng.**
>
> $$\neg\,\exists q\in\mathbb Q:\ q\cdot q=2$$

Cách đọc các ký hiệu: $\neg$ đọc là "không", $\exists$ đọc là "tồn tại", còn $\mathbb Q$ là tập hợp mọi phân số, kể cả những phân số có dấu trừ. Vậy dòng cuối nói: không tồn tại $q$ nào trong các phân số để $q$ nhân $q$ bằng $2$. $\mathbb N$ là tập hợp các số tự nhiên $0$, $1$, $2$ và cứ thế tiếp.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chữ "Có" nói về khẳng định đang viết | Nhan đề mà người thư ký không đọc | Hỏi xem điều gì đã được chứng minh rồi hãy mừng |
| Nói quá ít | Một số nguyên tố dưới một cái tên rất kêu | So khẳng định với cái tên |
| Điều kiện rỗng | Đàn voi của tôi, con nào cũng biết bay | Tìm một ví dụ thỏa mãn điều kiện |
| Ký hiệu và chữ | Dấu trừ dừng ở $0$, số $1$ được gọi là nguyên tố | Thử với $0$, $1$, $2$ và $4$ |
| Thay một chữ | *Số tự nhiên* vào chỗ *phân số* | Biết mỗi chữ làm việc gì |
| Ký tên | Dòng trống bên then thứ hai | Ký tên để chịu trách nhiệm là mình đã đọc |

## Thử nghĩ xem

1. Một tấm đồng nói: "Với mọi số tự nhiên $n$ đều có $n-1<n$", với dấu trừ dừng ở $0$. Câu này sai với $n$ nào? Thêm điều kiện gì thì đúng?
2. "Nếu số tự nhiên $n$ chẵn và $n^2$ lẻ thì $n$ lớn hơn $1000$." Người thư ký nói "Có". Định lý này có gì không ổn?
3. Có người cho bạn xem một định lý đã được máy kiểm tra, mang tên *số chẵn nào cũng là tổng của hai số nguyên tố*. Trước khi gọi cho tòa báo, bạn làm gì?

::: {.answers}
**Lời giải.** 1. Với $n=0$. Ở đó $0-1$ ra $0$, mà $0<0$ thì sai. Với $n\ge1$ câu này đúng, nên chỉ cần thêm điều kiện $0<n$. 2. Chứng minh thì không sao cả. Nhưng bình phương của số chẵn là số chẵn, nên không $n$ nào thỏa mãn cả hai điều kiện, và định lý chẳng nói về cái gì. 3. Đọc khẳng định, đừng đọc cái tên. Trong đó có mọi số chẵn từ $4$ trở đi, hay chỉ có vài số? Chữ "nguyên tố" ở đó nghĩa là gì, có tính cả số $1$ không? Có món nợ nào giấu bên dưới không? Còn đúng theo cái tên thì câu ấy sai với số $2$, vì tổng nhỏ nhất của hai số nguyên tố là $2+2=4$. Với mọi số chẵn từ $4$ trở đi thì đây là một câu hỏi mở nổi tiếng: đến nay chưa ai chứng minh được, cũng chưa ai tìm ra ngoại lệ. Vậy nếu có lời giải thật thì đúng là tin lớn.
:::

## Ghi chú lịch sử

**Ông đọc được khẳng định.** Ngày 5 tháng 12 năm 2020, nhà toán học Peter Scholze gửi một lời đề nghị tới những người làm việc với Lean. Ông cùng Dustin Clausen đã chứng minh một định lý khó, và ông viết rằng mình vẫn còn đôi chút nghi ngờ. Nửa năm sau, máy đã kiểm tra xong phần làm ông lo, và ông không còn nghi ngờ gì. Có người hỏi ông có đọc được văn bản bằng Lean không. Ông đáp rằng các định nghĩa và định lý dễ đọc đến bất ngờ, còn các chứng minh thì ông không đọc nổi. Ngày 14 tháng 7 năm 2022, toàn bộ định lý được hoàn tất, do một nhóm mà Johan Commelin dẫn dắt.

*Nguồn: Peter Scholze, "Liquid tensor experiment" (2020) và "Half a year of the Liquid Tensor Experiment" (2021), Xena Project; blog của cộng đồng Lean, "Completion of the Liquid Tensor Experiment" (2022).*
