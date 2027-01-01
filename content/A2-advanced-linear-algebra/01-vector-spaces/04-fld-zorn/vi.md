---
title: Dòng chữ trên tấm thẻ trắng
form: 2
quote: "Tấm này không có lỗi nào. Trên đó đã có chữ nào đâu mà sai."
by: "Ông Forsolk, nói về một tấm thẻ trống"
---

Ông Forsolk viết đầu đề trước, vì đầu đề bao giờ cũng dễ: *Các lọ của kệ này.* Rồi ông nhìn cái kệ. Rồi ông nhìn tấm thẻ.

Với kệ công thức, ông đã điền một tấm thẻ như thế từ nhiều năm trước, trên đó ghi $1,x,x^2,\dots$ Đó là một cơ sở: từ những lọ ấy pha được mọi công thức, và mỗi công thức chỉ có một hóa đơn. Với kệ phiếu ghi hai số, thẻ ghi $(1,0)$ và $(0,1)$. Lần này đến lượt kệ chứa mọi dãy số vô tận, và sau chuyện của Oliver hôm trước, chẳng ai muốn đọc cho ông viết chữ đầu tiên. Những lọ đánh số được là quá ít cho kệ ấy. Vậy có những lọ nào đủ dùng hay không?

![Hình 1. Hai tấm thẻ đã điền xong. Tấm thứ ba, dành cho kệ chứa mọi dãy số vô tận, mới có đầu đề, bên dưới chưa có gì.](figs/01-vi.svg)

"Có thì phải lấy ra được," Oliver nói, "còn không lấy ra được thì là không có." Câu này nghe đáng khắc lên trên cửa. Nhưng trong truyện này thì câu ấy sai.

## Cho thêm một lọ vào

Alice làm ngược lại. Cô không đòi có đủ mọi lọ ngay một lúc. Cô lấy vài lọ độc lập tuyến tính, nghĩa là món nào cũng chỉ có một hóa đơn, rồi hỏi xem có thể cho thêm lọ nào vào nữa không.

Khi nào thì một lọ $v$ được vào? Nếu $v$ pha được từ các lọ đang có thì không, vì khi ấy $v$ có hai hóa đơn. Nhưng nếu $v$ **không** pha được từ các lọ ấy thì cứ việc vào, chẳng hại gì. Giả sử họ đã thêm $v$ có một hóa đơn cho $\mathbf 0$, trong đó lượng của $v$ là $a$:

$$a\,v+(\text{vài lọ cũ})=\mathbf 0$$

Nếu $a$ khác 0, ta chia cho $a$, và $v$ hóa ra pha được từ các lọ cũ. Mà ta đã giả sử là không pha được như thế. Vậy $a=0$, trên hóa đơn chỉ còn các lọ cũ, mà các lọ cũ thì độc lập tuyến tính, nên mọi lượng còn lại cũng bằng 0.

![Hình 2. Hai mũi tên độc lập tuyến tính với tới cả một mặt phẳng. Mũi tên v chĩa ra ngoài mặt phẳng ấy thì được vào thêm, còn mũi tên w nằm trong mặt phẳng thì không.](figs/02-vi.svg)

Thế là có kế hoạch. Chừng nào trên kệ còn thứ không pha được, hãy đặt chính thứ ấy ra phía trước thành một lọ. Còn khi không lọ nào vào thêm được nữa? Khi ấy chẳng còn thứ gì không pha được. Các lọ vừa độc lập tuyến tính vừa với tới tất cả, và đó là một cơ sở. Một họ độc lập tuyến tính không thể mở rộng thêm chính là một cơ sở.

"Vậy ta cứ làm đến khi nào xong," Oliver nói. Cậu bày ra $e_1$, rồi $e_2$, rồi $e_3$. Hôm trước đã được một bài học, nên lần này cậu không tự mình đi tới cuối kệ. Cậu tưởng tượng là mình đã đi rồi. Tất cả $e_1,e_2,e_3,\dots$ đứng thành một hàng. Đã xong chưa?

Chưa xong. Dãy số $(1,1,1,\dots)$ vẫn vào thêm được, và đó là bước đầu tiên của ngày thứ hai. Nhưng hết ngày thứ hai, rồi hết ngày thứ một trăm, những lọ đã bày ra vẫn đánh số được, mà truyện 1.3 đã cho thấy một dãy lọ như thế là không đủ cho kệ này. Vậy "cứ đi mãi" không phải là một chứng minh. Sau mỗi bước ta được một họ lớn hơn, nhưng chẳng có lý do nào để một họ trong số đó là họ cuối cùng.

## Hộp trong hộp

Nãy giờ giáo sư vẫn nhắm mắt ngồi nghe. Giờ ông hỏi: "Cuối một ngày như thế, khi đã đi vô hạn bước, các cháu có gì trong tay?"

Alice vẽ mỗi chặng thành một cái hộp: hộp chứa $e_1$, bọc ngoài là hộp chứa $e_1,e_2$, bọc ngoài nữa là hộp chứa $e_1,e_2,e_3$, và cứ thế. Lấy hai hộp bất kỳ, thế nào cũng có một hộp nằm trong hộp kia. Một bộ sưu tập các tập hợp có tính chất ấy gọi là một **xích**. Xích không nhất thiết dừng lại sau một ngày. Thêm các hộp của ngày thứ hai, mỗi hộp bọc ngoài mọi hộp của ngày đầu, ta vẫn được một xích.

Sau cùng, ta gom tất cả những gì nằm trong một hộp nào đó. Họ lớn này có còn độc lập tuyến tính không? Từng hộp thì có. Nhưng họ lớn chưa chắc là một trong các hộp ấy, và biết đâu tới phút chót lại có lỗi lẻn vào.

![Hình 3. Vài hộp của một xích, và một hộp lớn bọc ngoài tất cả. Lỗi nếu có cũng chỉ cần vài lọ, ở đây là ba, và ba lọ ấy đã cùng nằm trong một hộp phía trong.](figs/03-vi.svg)

Không có lỗi nào lẻn vào cả, và lý do lại là cái giỏ. Lỗi nghĩa là một hóa đơn cho $\mathbf 0$ với các lượng khác 0. Nhưng hóa đơn nào cũng chỉ có hữu hạn dòng! Mỗi lọ trên hóa đơn từng nằm trong một hộp, vậy chỉ có hữu hạn hộp phải xét, và trong một xích thì hộp lớn nhất trong số đó chứa hết các hộp kia. Thế là cả tờ hóa đơn đã nằm gọn trong một hộp, mà hộp này thì độc lập tuyến tính. Cái điều làm chuyến đi của Oliver vô vọng giờ lại giữ cho hộp lớn được an toàn.

::: {.verse}
**Hộp trong hộp**

| Hộp con nằm gọn hộp to,
| Ngoài cùng một hộp ôm cho đủ đầy.
| Có chăng lỗi mới nào đây,
| Mà trong hộp nhỏ trước nay chưa từng?
|
| Hóa đơn dài mấy cũng dừng
| Sau vài chục lọ, ta từng đếm xong.
| Bấy nhiêu lọ ở bên trong
| Cùng chung một hộp, hộp không lỗi nào.
:::

Vậy dựng xích nào từ các họ độc lập tuyến tính đi nữa, vẫn có một họ độc lập tuyến tính chứa hết các họ trong xích, và từ đó lại đi tiếp được. Chỉ còn thiếu mỗi chữ "xong".

## Mệnh đề lo nốt phần còn lại

Chữ ấy có được nhờ một mệnh đề mang tên Max Zorn.

**Bổ đề Zorn.** Cho một bộ sưu tập không rỗng gồm các tập hợp. Giả sử với mỗi xích trong đó, bộ sưu tập đều có một phần tử chứa hết các tập của xích. Khi ấy bộ sưu tập có một **phần tử tối đại**: một phần tử không nằm trong phần tử nào lớn hơn.

| Từ | Trong nhà kho |
|---|---|
| Bộ sưu tập | mọi họ lọ độc lập tuyến tính của kệ này |
| Xích | các hộp, hộp nọ nằm trong hộp kia |
| Phần tử chứa cả xích | hộp lớn, vẫn độc lập tuyến tính |
| Phần tử tối đại | họ độc lập tuyến tính không cho thêm được lọ nào: một cơ sở |

"Tối đại" không có nghĩa là "lớn nhất trong tất cả". Với các công thức có lũy thừa tới $x$, hai họ $\{1,x\}$ và $\{1,1+x\}$ đều tối đại, mà không họ nào nằm trong họ kia.

Điều kiện về các xích không phải viết cho có. Hãy lấy bộ sưu tập gồm mọi họ công thức độc lập tuyến tính **hữu hạn**. Các hộp $\{1\}$, $\{1,x\}$, $\{1,x,x^2\}$ và cứ thế là một xích, nhưng hộp lớn bọc ngoài có vô hạn lọ, nên không thuộc bộ sưu tập. Và đúng là ở đây không có phần tử tối đại: với họ hữu hạn nào ta cũng thêm được một lũy thừa cao hơn mọi lũy thừa đang có.

![Hình 4. Bên trái, quanh xích nào cũng có một phần tử của bộ sưu tập. Bên phải chỉ cho phép các họ hữu hạn, và không phần tử nào bọc được cả xích.](figs/04-vi.svg)

Vì sao bổ đề Zorn đúng? Chỗ này phải nói thật. Truyện này không chứng minh bổ đề Zorn, và bổ đề ấy cũng không suy ra được từ các tiên đề khác về tập hợp, tức là những quy ước đầu tiên mà ta chấp nhận. Các nhà toán học thừa nhận bổ đề như một tiên đề riêng. Bổ đề nói cùng một điều với một tiên đề khác, **tiên đề chọn**: có bao nhiêu hộp đi nữa, miễn là không hộp nào rỗng, ta được phép lấy từ mỗi hộp một thứ, dù không có quy tắc nào bảo phải lấy thứ gì. Việc hai tiên đề nói cùng một điều là một định lý, và ta cũng tạm tin. Tập F1 đã gặp tiên đề chọn ở những trang cuối về tập vô hạn.

Trả cái giá ấy, ta được nhiều thứ. **Mọi không gian vector đều có cơ sở**, trên kệ có gì cũng vậy. Hơn thế, ta có thể bắt đầu các hộp từ một họ độc lập tuyến tính bất kỳ, nên họ độc lập tuyến tính nào cũng mở rộng được thành một cơ sở. Còn nếu có một hệ sinh, ta có thể chỉ cho phép lấy lọ trong hệ ấy. Một họ độc lập tuyến tính tối đại gồm những lọ như thế là một cơ sở: mọi lọ khác của hệ đều pha được từ các lọ đã chọn, nên thứ gì cũng pha được. Khi có một hệ sinh hữu hạn thì chẳng cần tới bổ đề. Truyện 1.5 sẽ cho thấy lúc ấy không họ độc lập tuyến tính nào nhiều lọ hơn hệ sinh, nên việc cho thêm lọ thế nào cũng phải dừng.

## Trên thẻ ghi gì?

Vậy là cuối cùng ông Forsolk cũng viết được. Dưới đầu đề, ông viết bằng nét chữ chắc nịch: *Kệ này có cơ sở.*

Oliver cúi xuống tấm thẻ. "Thế là những lọ nào?" Khoảng bên dưới vẫn trắng. Chứng minh nói rằng có một họ tối đại, nhưng chẳng chỉ ra được tên lọ nào, trừ mấy lọ đầu.

![Hình 5. Tấm thẻ như đang treo ở đó hôm nay.](figs/05-vi.svg)

::: {.verse}
**Tấm thẻ trắng**

| Thẻ ghi: có cơ sở.
| Rồi hết, chẳng thêm gì.
| Oliver lật ngược
| Xem mặt sau có chi.
|
| Mặt sau cũng trắng nốt.
| Cậu hỏi: lọ nào đây?
| Thẻ không sai một chữ,
| Mà cậu ấm ức thay.
:::

Có làm được gì với một cơ sở chưa ai trông thấy không? Có một cô bán ruy băng làm được. Quy tắc của cô là hai đoạn mua chung thì giá bằng giá từng đoạn cộng lại, $f(s+t)=f(s)+f(t)$. Vậy ruy băng dài gấp đôi thì giá gấp đôi, vì đó là hai đoạn bằng nhau. Nửa đoạn thì nửa giá, và $\frac34$ đoạn thì $\frac34$ giá. Ai cũng nghĩ khi ấy giá tỉ lệ với độ dài, dù độ dài là bao nhiêu. Nhưng cô lấy 1 đồng cho 1 mét, và để khuyến mại, 0 đồng cho $\sqrt2$ mét.

Cô có được phép làm thế không? Các số thực là một không gian vector trên trường số hữu tỉ, vì độ dài thì cộng được, và nhân được với số hữu tỉ. Trong không gian này, $1$ và $\sqrt2$ độc lập tuyến tính, bởi $\sqrt2$ không phải là số hữu tỉ. Vậy mỗi độ dài $a+b\sqrt2$ với $a$, $b$ hữu tỉ chỉ có một hóa đơn, và cô cứ việc lấy giá $a$. Không người khách nào tìm được chỗ mâu thuẫn trong cách tính giá ấy.

| Độ dài | Tính ra mét, khoảng | Giá |
|---|---|---|
| $1$ | 1 | 1 |
| $2\sqrt2$ | 2,83 | 0 |
| $3-2\sqrt2$ | 0,17 | 3 |
| $3+2\sqrt2$ | 5,83 | 3 |

Đoạn dài bằng một gang tay giá ba đồng, còn đoạn dài bằng cái ghế sô pha thì cho không. Thế những độ dài khác, $\sqrt3$ hay $\pi$? Hãy mở rộng $1,\sqrt2$ thành một cơ sở của tất cả số thực trên trường số hữu tỉ, rồi cho mọi phần tử khác của cơ sở giá 0. Bây giờ độ dài nào cũng có giá, và cộng lại vẫn khớp. Không ai lập nổi bảng giá đầy đủ. Nhưng việc bảng giá ấy tồn tại dạy ta một điều: chỉ biết "giá các phần cộng lại thành giá cả đoạn" thì chưa đủ để kết luận giá tỉ lệ với độ dài. Phải có thêm một điều kiện, chẳng hạn "không giá nào nhỏ hơn 0". Khi ấy đoạn dài hơn không bao giờ rẻ hơn đoạn ngắn hơn, và mỗi độ dài bị kẹp giữa những số hữu tỉ, mà với số hữu tỉ thì giá đúng là tỉ lệ.

![Hình 6. Giá của các độ dài a + b√2 với a, b nguyên từ −4 đến 4. Đường thẳng là giá tỉ lệ với độ dài. Mọi điểm ở đây đều tuân theo quy tắc f(s + t) = f(s) + f(t).](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Con đường của truyện này. Bước đi từ xích tới phần tử tối đại là bước ta tạm tin.](figs/07-vi.svg)

Tấm thẻ được treo lên. Oliver đi quanh tấm thẻ thêm một vòng, rồi bảo rằng chữ "có" thì cậu cũng đành chịu được, nhưng ít ra cậu muốn biết là có bao nhiêu lọ. Câu hỏi hay, và trong đó có một cái bẫy. Hai người chọn hai bộ lọ khác nhau cho cùng một kệ, liệu có nhất thiết phải dùng số lọ bằng nhau không?

## Bí mật toán học

> **Mở rộng:** nếu $S$ là tập độc lập tuyến tính trong $V$ và $v$ không thuộc không gian sinh bởi $S$, thì $S\cup\{v\}$ độc lập tuyến tính. Vậy một tập độc lập tuyến tính tối đại là một cơ sở.
>
> **Xích:** một bộ sưu tập các tập hợp mà với hai tập bất kỳ $A$, $B$ trong đó, $A\subseteq B$ hoặc $B\subseteq A$.
>
> **Bổ đề Zorn** (một tiên đề, tương đương với tiên đề chọn): nếu trong một bộ sưu tập không rỗng $\mathcal C$ gồm các tập hợp, mỗi xích đều có một phần tử của $\mathcal C$ chứa mọi tập của xích, thì $\mathcal C$ có một phần tử tối đại.
>
> **Định lý.** Cho $V$ là không gian vector trên trường $F$.
>
> 1. $V$ có cơ sở.
> 2. Mỗi tập độc lập tuyến tính nằm trong một cơ sở.
> 3. Mỗi hệ sinh của $V$ chứa một cơ sở.
> 4. Mỗi không gian con $W$ có một **phần bù**: một không gian con $U$ sao cho mỗi $v$ trong $V$ viết được thành $v=w+u$ với đúng một $w$ thuộc $W$ và đúng một $u$ thuộc $U$.

Cách đọc các ký hiệu: $S\cup\{v\}$ là tập $S$ thêm $v$ vào, còn $A\subseteq B$ nghĩa là mọi phần tử của $A$ đều thuộc $B$. Với dòng 4, ta lấy một cơ sở của $W$ rồi mở rộng thành cơ sở của $V$. Các phần tử thêm vào sinh ra $U$. Đó là một lựa chọn: trong mặt phẳng, đường thẳng nào qua $\mathbf 0$ mà khác $W$ cũng là phần bù của đường thẳng $W$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một lọ được vào thêm | Mũi tên chĩa ra ngoài mặt phẳng | Mở rộng một họ mà không sinh lỗi |
| Xích | Hộp nọ trong hộp kia | Mô tả những gì đạt được sau vô hạn bước |
| Hộp lớn | Hóa đơn chỉ có hữu hạn dòng | Chứng minh tới cuối vẫn không hỏng gì |
| Tối đại | Không lọ nào vào thêm được | Đó là một cơ sở |
| "Có" | Tấm thẻ trắng với một câu đúng | Chứng minh những điều về mọi không gian vector |

## Thử nghĩ xem

1. Họ $(1,1,0)$, $(0,1,1)$ gồm các bộ ba số hữu tỉ là độc lập tuyến tính. Hãy mở rộng thành một cơ sở.
2. Xét bộ sưu tập mọi tập con của $\{1,2,3,\dots\}$ không chứa **đủ** tất cả các số. Có phần tử tối đại không? Điều kiện của bổ đề Zorn có đúng không?
3. Cô bán ruy băng lấy bao nhiêu cho $5-\sqrt2$ mét và cho $\sqrt2-1$ mét?

::: {.answers}
**Lời giải.** 1. Cần một bộ số không pha được từ hai bộ kia. Những thứ pha được là $(a,a+b,b)$, tức là số ở giữa bằng tổng hai số ngoài. Bộ $(1,0,0)$ không như vậy nên được vào thêm. Ba bộ này là một cơ sở, vì từ đó ta được $(0,1,0)$ rồi $(0,0,1)$. 2. Có nhiều phần tử tối đại: tất cả các số trừ đúng một số, ví dụ trừ số 7. Nhưng điều kiện thì không đúng. Các tập $\{1\}$, $\{1,2\}$, $\{1,2,3\}$ và cứ thế là một xích, mà chỉ tập gồm mọi số mới chứa hết các tập ấy. Vậy bổ đề nói "nếu", còn phần tử tối đại vẫn có thể tồn tại khi không có điều kiện này. 3. Với $5-\sqrt2$, cô lấy 5 đồng. Với $\sqrt2-1$, giá là $-1$: ai chịu mang đoạn ấy đi thì được cô trả một đồng.
:::

## Ghi chú lịch sử

**Cái tên mà Zorn không đặt.** Max Zorn sinh ở Krefeld năm 1906. Năm 1935 ông đăng bài báo "A remark on method in transfinite algebra". Ông gọi mệnh đề của mình là "nguyên lý tối đại", và muốn đại số dùng nguyên lý ấy như một tiên đề. Trước đó Felix Hausdorff và Kazimierz Kuratowski đã nêu những nguyên lý tương tự. Cái tên "bổ đề Zorn" được in trong một cuốn sách của John Tukey năm 1940. Về sau chính Zorn kể rằng cái tên ấy đã truyền miệng từ trước khi bài báo ra đời. Nhiều năm liền, ông còn ra một bản tin chỉ có một tờ giấy, tự gọi là tờ báo nhỏ nhất thế giới.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Max August Zorn", MacTutor, University of St Andrews; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (Z)".*

**Một cơ sở cho mọi số thực.** Năm 1905, Georg Hamel dùng một cơ sở như thế cho đúng câu hỏi của cô bán ruy băng: những hàm số nào thỏa mãn $f(s+t)=f(s)+f(t)$? Ông lấy một cơ sở của các số thực trên trường số hữu tỉ, và đó là một trong những bài báo đầu tiên công khai dùng tiên đề chọn. Đến nay, loại cơ sở này vẫn được gọi là cơ sở Hamel.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Karl Wilhelm Hamel", MacTutor, University of St Andrews.*
