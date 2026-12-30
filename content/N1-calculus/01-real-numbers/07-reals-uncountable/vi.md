---
title: Người khách không có trong danh sách nào
form: 2
quote: "Ai cũng có tên trong danh sách. Ai không có, xin khiếu nại với người đứng cuối danh sách."
by: "Thông báo của văn phòng đò"
---

Cuốn sổ mà văn phòng đò gửi xuống bến thứ nhất có trang đầu mà không có trang cuối. Lá thư kèm theo viết rằng văn phòng muốn mọi việc vào nền nếp. Trên sợi dây đò, giữa vạch $0$ và vạch $1$, có rất nhiều điểm. Văn phòng đã quyết: từ nay mỗi điểm là chỗ của đúng một người khách, và khách nào cũng phải được ghi vào sổ, mỗi người một dòng. Bà Fenoth, người lái đò, muốn dùng bao nhiêu dòng cũng được. Bà chỉ phải lo sao cho đừng sót ai.

"Dòng vô tận," Oliver nói, "khách vô tận. Thế là vừa khớp." Cậu gọt hai cây bút chì. Liệu có vừa khớp không?

## Các phân số rất biết điều

Họ bắt đầu với những người khách đứng ở phân số, và ngay đó đã có chuyện. Ai đứng đầu? Người ở $0$, điều đó rõ rồi. Thế ai đứng kế? Người ở $\frac1{100}$ chăng? Nhưng trước người ấy còn người ở $\frac1{200}$, rồi trước nữa là $\frac1{400}$. Giữa $0$ và phân số nào cũng còn một phân số khác. Vậy chẳng có ai đứng kế cả, và cứ men theo dây từ trái sang phải thì đến dòng $2$ cũng không tới nổi.

Nhưng có ai bảo cuốn sổ phải đi theo sợi dây đâu. Alice đi theo mẫu số. Trước hết là $0$ và $1$, rồi đến các phần hai, các phần ba, các phần tư. Người khách nào đã có trong sổ, như $\frac24$ đã ghi dưới tên $\frac12$, thì không ghi lại nữa.

| Dòng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Phân số | 0 | 1 | 1/2 | 1/3 | 2/3 | 1/4 | 3/4 | 1/5 |

![Hình 1. Các phân số xếp theo mẫu số. Chúng rải khắp sợi dây, vậy mà mỗi phân số vẫn có một dòng.](figs/01-vi.svg)

Với mỗi mẫu số chỉ có hữu hạn phân số, nên phân số nào sớm muộn cũng đến lượt. Người khách ở $\frac37$ đứng ở dòng $16$. Một tập hợp mà các phần tử có thể ghi thành danh sách như thế, hết dòng này đến dòng khác, phần tử nào cũng có dòng của mình, gọi là tập **đếm được**. Phần tử có thể nhiều vô tận. Điều cần là với bất kỳ ai trong đó, bạn cũng nói được: "Bạn có một dòng, và dòng ấy mang số này."

Cuốn sổ vô tận lại còn rất dễ tính. Có người bị quên thì mọi người khác lùi xuống một dòng, và người ấy vào dòng $1$. Có thêm một cuốn vô tận thứ hai thì lần lượt lấy một dòng ở cuốn này, một dòng ở cuốn kia, và lại được một cuốn duy nhất. Oliver thích điều ấy đến nỗi lấy luôn làm kế hoạch. "Mình cứ ghi," cậu nói. "Thiếu ai thì thêm người ấy. Cuối cùng là đủ hết."

## Người thanh tra

Gặp chuyện còn ngờ, văn phòng đò sẽ cử thanh tra xuống. Lần này gấp quá, chẳng mời được ai, nên Alice tự nhận luôn việc ấy, vì cô không tin kế hoạch của Oliver. Nhưng một cuốn sổ không có trang cuối thì làm sao chỉ ra được là còn thiếu? Lật cho hết thì không thể. Thế là cô lật ngược vấn đề. "Cứ cho là cậu ghi xong rồi," cô nói. "Sổ của cậu đây, dòng nào cũng có người. Cậu đọc cho tớ nghe, từng dòng một. Tớ sẽ tìm một người không có trong đó."

Để làm việc ấy cô không cần danh sách nào, chỉ cần một cái hộp, tức là một khúc dây kể cả hai đầu. Lúc đầu hộp là cả khúc từ $0$ đến $1$. Cô chia hộp thành ba phần bằng nhau, phần nào cũng có đủ hai đầu. Oliver đọc lên một số. Cô giữ lại một phần không chứa số ấy, và bỏ hai phần kia đi.

"Dòng một," Oliver đọc, "không phẩy hai." Số này nằm ở phần bên trái, từ $0$ đến $\frac13$. Alice giữ phần giữa, từ $\frac13$ đến $\frac23$. Sau này cô tìm thấy ai trong hộp này thì người ấy cũng không phải là khách của dòng $1$.

Rồi cô lại chia phần ấy làm ba. Dòng $2$ là $0{,}5$, ở ngay chính giữa. Phần bên trái không chứa nó, nên cô giữ phần bên trái.

| Dòng | Số Oliver đọc | Phần Alice giữ | Hộp mới |
|---:|---:|---|---|
| 1 | 0,2 | giữa | từ 1/3 đến 2/3 |
| 2 | 0,5 | trái | từ 1/3 đến 4/9 |
| 3 | 0,35 | giữa | từ 10/27 đến 11/27 |
| 4 | 0,39 | trái | từ 30/81 đến 31/81, khoảng 0,370 đến 0,383 |

![Hình 2. Bốn dòng trong sổ và những phần Alice giữ lại. Mỗi hàng là khúc tô màu của hàng trên, vẽ phóng to.](figs/02-vi.svg)

Có khi nào cả ba phần đều chứa số ấy không? Không. Phần bên trái và phần bên phải không chạm nhau, nên không số nào nằm trong cả hai. Một số thì nằm trong một phần, hoặc trong hai phần nếu rơi đúng vào nơi chúng giáp nhau, hoặc không nằm trong phần nào nếu nó vốn đã ở ngoài hộp. Lúc nào cũng còn một phần trống. Nếu có nhiều phần trống thì Alice lấy phần ngoài cùng bên trái, cho khỏi cãi nhau.

Việc đọc sổ tiếp tục từng dòng, và mỗi dòng làm hộp ngắn lại. Ta đã gặp những chiếc hộp như thế trong bưu kiện của giáo sư Abel. Hộp sau nằm trong hộp trước, và hộp nào cũng có đủ hai đầu. Khi ấy tiên đề về tính đầy đủ, quy tắc thứ mười hai của sợi dây, đã bảo đảm một điều: có một điểm $y$ nằm trong *tất cả* các hộp.

Ai đứng ở $y$? Có phải người ở dòng $1$ không? Không, vì người ấy ở ngoài hộp $1$, còn $y$ ở trong. Người ở dòng $2$? Ở ngoài hộp $2$. Người ở dòng $1000$? Ở ngoài hộp $1000$. Với mỗi dòng đều có một cái hộp đã gạt người khách của dòng ấy ra, mà $y$ thì vẫn ở trong hộp đó. Vậy $y$ là một điểm giữa $0$ và $1$, ở đó có một người khách, và người ấy không đứng ở dòng nào cả.

![Hình 3. Mỗi dòng trong sổ mất người khách của mình ở một cái hộp. Điểm y thì ở lại trong tất cả các hộp.](figs/03-vi.svg)

## Còn một người nữa

"Thì ghi người ấy vào," Oliver nói. Cậu cho mọi người khác lùi xuống một dòng và ghi người khách $y$ vào dòng $1$. Giờ thì sổ đã đủ.

"Cậu đọc cho tớ nghe đi," Alice nói.

Cô bắt đầu lại từ cả khúc dây. Dòng $1$ mới đưa cô sang một phần khác lúc nãy, các hộp cũng thành ra khác hẳn, và cuối cùng lại có một điểm nằm trong tất cả các hộp mà không có trong danh sách. Cậu ghi nốt người ấy. Cô bảo cậu đọc lại.

::: {.verse}
**Người đứng ngoài sổ**

| "Ghi xong!" thầy ký vỗ bàn,
| "Còn ai chưa có trong hàng này đây?"
| Có người khẽ đáp: "Tôi, thầy."
| Thầy ghi dòng một, cả dây lùi dần.
| Thầy ngồi hỏi lại một lần:
| "Còn ai?" "Tôi!" tiếng thật gần, đáp ngay.
| Ghi rồi lại hỏi, lạ thay,
| Phía sau lại một bàn tay giơ lên.
| Thầy ngồi phịch xuống, bỏ quên
| Bút chì trong chén, sổ bên cạnh mình.
| Sổ không trang cuối, thật tình,
| Mà ngoài cửa vẫn một hình người trông.
:::

Oliver làm việc cẩn thận, lại kiên nhẫn. Nhưng hãy để ý thứ tự các nước đi. Trước hết phải có cả cuốn sổ, cuốn nào cũng được, với đủ mọi dòng. Sau đó Alice mới gọi tên một người khách không có trong ấy. Ghi thêm người này vào thì được, nhưng khi ấy đã là một cuốn sổ khác, và cuốn ấy lại bỏ sót một người khác. Không cuốn nào có đủ mọi người.

Vậy không thể ghi các điểm giữa $0$ và $1$ thành một danh sách. Tập các điểm ấy là **không đếm được**. Cái "vô tận" này khác với cái "vô tận" của các phân số. Các phân số thì còn vừa trong sổ.

## Vì sao với phân số lại không được

Đến đây Alice đâm ra nghi ngờ chính mình. Có phải cô đã chứng minh quá tay không? Nếu Oliver đọc cho cô danh sách các phân số thì cô cũng tìm ra một người không có trong ấy. Mà danh sách các phân số thì đã đủ rồi.

![Hình 4. Bốn chiếc hộp đầu tiên tránh danh sách mọi phân số. Các hộp khép lại quanh một điểm không có phân số nào.](figs/04-vi.svg)

Cả hai điều đều đúng. Điểm cô tìm được khi ấy không phải là phân số. Trên đường thẳng chỉ có phân số cũng có những chiếc hộp ấy, có điều chẳng có gì nằm trong tất cả các hộp. Nhờ quy tắc thứ mười hai mà cuối đường có một người khách đứng thật, và không quy tắc nào khác làm thay được.

Việc chia làm ba cũng có lý do. Nếu chia đôi mà Oliver đọc $0{,}5$ thì cô bí ngay, vì số này nằm trong cả hai nửa. Bỏ hai đầu đi cũng không xong. Những hộp không có đầu có thể khép lại mà bên trong chẳng còn gì, cứ hỏi hạt đậu của Oliver thì biết.

## Làm lại bằng chữ số

Bà Fenoth vừa lau đèn vừa nghe. Bà không mặn mà với chuyện chia ba. Nhưng bà còn giữ trang đầu một cuốn sổ của ai đó ở bến thứ ba. Bà lia ngón tay trên trang giấy, từ góc trên bên trái xuống góc dưới bên phải.

| Dòng | Số | Chữ số trên đường chéo | Chữ số mới |
|---:|---|---:|---:|
| 1 | 0,**2**7182 | 2 | 5 |
| 2 | 0,3**5**355 | 5 | 4 |
| 3 | 0,14**1**59 | 1 | 5 |
| 4 | 0,500**0**0 | 0 | 5 |
| 5 | 0,5773**5** | 5 | 4 |

![Hình 5. Các chữ số trên đường chéo, và một hàng chữ số khác với mỗi dòng ở một vị trí.](figs/05-vi.svg)

Lấy chữ số thứ nhất của dòng $1$, chữ số thứ hai của dòng $2$, chữ số thứ ba của dòng $3$, rồi đổi hết: chữ số $5$ thành $4$, còn chữ số nào khác thì thành $5$. Ta được $0{,}54554\ldots$ Số này không ở dòng $1$, vì chữ số thứ nhất khác. Cũng không ở dòng $2$, vì chữ số thứ hai khác. Cách làm này gọi là **lập luận đường chéo**. Chỉ có một điều phải cẩn thận: có những số mang hai địa chỉ, như $1=0{,}999\ldots$ Khi nào thì có chuyện ấy? Một số chỉ có thêm địa chỉ thứ hai nếu đến một bước nào đó nó nằm đúng ranh giới của hai hộp, nên chọn hộp nào cũng được. Chọn hộp bên phải thì số ấy là đầu trái của hộp, và từ đó trở đi toàn chữ số $0$. Chọn hộp bên trái thì nó là đầu phải, và từ đó trở đi toàn chữ số $9$. Hàng mới chỉ gồm chữ số $4$ và $5$, nên chỉ có một địa chỉ.

## Những người còn lại là ai?

Các phân số ghi vừa một cuốn sổ. Giả sử những điểm không có phân số cũng ghi vừa một cuốn thứ hai, thì ta trộn hai cuốn, lần lượt mỗi cuốn một dòng, và được tất cả trong một cuốn. Điều đó không thể có. Vậy phần lớn khách đứng ở những điểm không có phân số. Người ở $\sqrt2-1$ là một trong số đó, và những người như thế thì đông vô kể.

Hay họ đều đứng ở các căn? Không, vì căn của các phân số cũng ghi vừa một cuốn sổ. Muốn gọi tên một căn như thế chỉ cần ba số nguyên dương: với $\sqrt[n]{p/q}$ thì đó là $n$, $p$ và $q$. Trước hết ghi những căn có tổng ba số ấy bằng $3$, rồi những căn có tổng bằng $4$, cứ thế mãi. Mỗi tổng chỉ ứng với hữu hạn căn, nên căn nào sớm muộn cũng đến lượt.

Còn một cuốn sổ dày hơn nữa. Một số cũng có thể cho bằng cách tính ra các chữ số của nó, mà cách tính nào máy làm theo được thì gọi là một chương trình máy tính. Chương trình là một văn bản có hữu hạn chữ cái. Mọi văn bản như thế có thể ghi thành danh sách: trước hết là những văn bản một chữ cái, rồi hai chữ cái, cứ thế mãi, cùng độ dài thì xếp theo bảng chữ cái. Vậy các chương trình ghi vừa một cuốn sổ, và những số có chữ số do một chương trình nào đó in ra được cũng vậy. Phần còn lại thì không. Với phần lớn các số, không có chương trình nào, công thức nào hay cách tính nào cho ra được các chữ số. Bạn muốn bao nhiêu chữ số của $\pi$, máy tính cũng in ra được, nhưng $\pi$ là một trong những ngoại lệ.

![Hình 6. Những thứ ghi vừa một cuốn sổ: phân số, căn, các số có chương trình tính ra chữ số. Tất cả các số gộp lại thì không vừa.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ danh sách các phân số đến người khách không có trong danh sách nào.](figs/07-vi.svg)

Bà Fenoth gửi trả cuốn sổ cho văn phòng, còn trắng nguyên, kèm một lá thư lịch sự. Bà viết rằng không cuốn sổ nào đủ dài, kể cả cuốn không có trang cuối. Con tem đã dán, giấy lại còn chỗ, nên bà viết thêm mấy dòng:

::: {.verse}
**Thư gửi văn phòng**

| Sổ các ông đã tới,
| Xin gửi lại cho rồi.
| Giấy trắng và bìa đẹp,
| Nhưng không vừa, thế thôi.
|
| Các ông cứ đọc hết,
| Dòng nào cũng đọc lên,
| Tôi sẽ thưa ngay với:
| Còn một người thiếu tên.
|
| Tên người này dài lắm,
| Đọc cả đời chưa xong.
| Vé thì mua đủ cả,
| Xin các ông yên lòng.
:::

Tối hôm ấy Oliver ngồi bên cái thùng, ngắm sợi dây mới rất lâu. Phần lớn các điểm trên đó không có cách tính, nên mai sau cũng không ai viết ra giấy được một điểm như thế là điểm nào. "Thế thợ bện dây làm cách nào mà đặt chúng vào được?" cậu hỏi. Hỏi như vậy là phải. Ai đó đã làm ra tất cả những điểm ấy, từ một thứ gì đó. Từ thứ gì? Ngay tối ấy cậu viết thư hỏi thợ bện.

## Bí mật toán học

> **Đếm được.** Một tập hợp là **đếm được** nếu nó hữu hạn, hoặc nếu có thể ghi các phần tử của nó thành danh sách $x_1,x_2,x_3,\ldots$ sao cho phần tử nào cũng có mặt. Nếu không thì tập ấy là **không đếm được**.
>
> **Định lý.** Cho $x_1,x_2,x_3,\ldots$ là một danh sách bất kỳ các số thực. Khi đó có một số thực $y$ trong $[0;1]$ không nằm trong danh sách. Vậy $[0;1]$ không đếm được, và tập $\mathbb R$ mọi số thực cũng không đếm được.
>
> **Chứng minh.** Đặt $I_0=[0;1]$. Khi đã có $I_{n-1}$, chia nó thành ba đoạn bằng nhau. Điểm $x_n$ nằm trong nhiều nhất hai đoạn. Gọi $I_n$ là đoạn ngoài cùng bên trái không chứa $x_n$. Đó là một dãy đoạn lồng nhau, nên có một số $y$ nằm trong tất cả. Với mỗi $n$, $y$ thuộc $I_n$ còn $x_n$ thì không. Vậy $y\ne x_n$ với mọi $n$.
>
> **Hệ quả.** Tập các số hữu tỉ đếm được. Vậy tập các số vô tỉ không đếm được.

Cách đọc các ký hiệu: $x_n$ là số ở dòng $n$. $I_n$ là hộp có được sau dòng $n$. $y\ne x_n$ nghĩa là hai số ấy khác nhau.

Vì sao từ một khúc nhỏ lại suy ra được cả $\mathbb R$? Nếu có danh sách mọi số thực thì ta gạch bỏ các số ở ngoài $[0;1]$ và được một danh sách của $[0;1]$. Một phần của tập đếm được bao giờ cũng đếm được.

Hộp $I_n$ dài $\frac1{3^n}$, và độ dài này xuống thấp hơn bất kỳ số nào lớn hơn $0$. Vậy với mỗi danh sách, cách làm trên cho ra đúng một điểm $y$. Quy tắc chọn khác, chẳng hạn luôn lấy phần trống ngoài cùng bên phải, có thể cho một điểm khác.

Chữ "phần lớn" ở đây có nghĩa chính xác: bỏ khỏi các số thực một tập đếm được thì phần còn lại vẫn không đếm được. Chữ ấy không có nghĩa là tính ra được bao nhiêu phần trăm. Và giữa hai điểm bất kỳ vẫn có phân số, dù theo nghĩa này phân số hiếm đến đâu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Đếm được | Cuốn sổ mà ai cũng có một dòng | So sánh các tập vô hạn |
| Chia ba | Cái hộp né từng người khách | Tìm một người không có tên |
| Có danh sách rồi mới có $y$ | Bàn tay đưa lên ở phía sau | Hiểu vì sao ghi thêm cũng không xong |
| Đường chéo | Ngón tay đi từ góc trên bên trái xuống góc dưới bên phải | Chứng minh lại bằng các hàng chữ số |
| Không đếm được | Những số không có cách tính | Biết rằng phần lớn các số không có chương trình |

## Thử nghĩ xem

1. Dòng $5$ trong sổ của Oliver là $0{,}38$. Alice giữ phần nào?
2. Oliver nói: "Các số thập phân hữu hạn, như $0{,}5$ hay $0{,}375$, cũng không ghi thành danh sách được." Cậu nói có đúng không?
3. Oliver đổi quy tắc đường chéo thành "cộng $1$ vào mỗi chữ số, $9$ thì thành $0$". Hãy tìm một danh sách mà hàng mới là địa chỉ của một số đã có trong danh sách.

::: {.answers}
**Lời giải.** 1. Hộp đi từ $\frac{30}{81}\approx0{,}3704$ đến $\frac{31}{81}\approx0{,}3827$, các phần giáp nhau ở khoảng $0{,}3745$ và $0{,}3786$. Vậy $0{,}38$ nằm trong phần bên phải. Phần trái và phần giữa đều trống, nên cô giữ phần trái. 2. Không. Có hữu hạn số có một chữ số sau dấu phẩy, hữu hạn số có hai chữ số, v.v. Vậy có thể ghi chúng theo số chữ số. 3. Chẳng hạn dòng $1$ là $0{,}4999\ldots$, còn mọi dòng khác có chữ số $9$ trên đường chéo, như $0{,}9999\ldots$ Hàng mới là $0{,}5000\ldots$, mà đó chính là số ở dòng $1$.
:::

## Ghi chú lịch sử

**Điều mà nhan đề không nói.** Năm 1873, Georg Cantor chỉ ra rằng các phân số ghi được thành danh sách. Đến tháng Mười hai năm ấy, ông chứng minh được rằng các số thực thì không. Chứng minh in năm 1874, trong một bài báo mà nhan đề chỉ nhắc đến "số đại số". Đó là nghiệm của những phương trình có hệ số nguyên, như $x^2=2$. Cantor chỉ ra rằng chúng cũng ghi được thành danh sách. Vậy hầu hết các số còn chẳng phải là nghiệm của phương trình nào như thế. Lập luận đường chéo là chứng minh thứ hai, ông tìm ra nhiều năm sau. Năm 1936, Alan Turing viết về những số có chữ số do một cái máy in ra được. Ông cũng dùng một danh sách và đường chéo của nó, lần này là danh sách các máy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Cantor" và "The real numbers: Attempts to understand", MacTutor History of Mathematics Archive.*
