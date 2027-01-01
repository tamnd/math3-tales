---
title: Tối nghỉ của bác ghi số
form: 2
quote: "Tối nay tôi nghỉ, xưởng thực hành đóng cửa. Tôi sẽ ngồi trong đó. Xin đừng hỏi tôi điều gì."
by: "Mảnh giấy dán trên chiếc xô"
---

Lần đầu tiên sau ba mươi năm, bác ghi số được nghỉ một buổi tối, và bác không biết người ta làm gì với một buổi tối như thế. Bác bèn ra xưởng thực hành cạnh bức tường, ngồi lên chiếc xô của mình và chẳng nhìn vào đâu cả. Cả căn xưởng là của Alice và Oliver. Trên bàn thợ có một hộp đồng hồ dự phòng, bảy đồng xu, một con dao, một sợi dây và một quả cam. Quả cam là bữa tối của bác, và bác đã dặn hai bạn chớ quên.

## Phòng thí nghiệm

### 1. Chỉnh một đồng hồ

Đồng hồ $ax+by$ có hai con ốc, một con cho $a$ và một con cho $b$. Dưới đây là ba cặp thanh nối. Với mỗi cặp, đồng hồ phải chỉ 1 với thanh 1 và chỉ 0 với thanh 2. Lúc đầu nó được chỉnh là $x$ và chỉ 1 với cả hai thanh của cặp A. Trước khi vặn ốc, bạn hãy nói xem cặp nào sẽ làm khó bạn, và có cách chỉnh nào dùng được cho cả hai cặp không.

::: {.play #spare-gauge}
![](figs/01-vi.svg)

**Bạn có chỉnh được đồng hồ để nó chỉ 1 với thanh 1 và chỉ 0 với thanh 2 không?** Mỗi lần vặn, con ốc đi nửa đơn vị.

Trên giấy thì làm thế này. Vẽ hai thanh từ $(0;\ 0)$ trên giấy kẻ ô. Kẻ đường số 0 của đồng hồ dọc theo thanh 2, rồi kẻ một đường song song qua đầu mút thanh 1. Đó là đường số 1. Từ $(0;\ 0)$, đi một bước sang phải rồi đọc đồng hồ ở đó: ta được $a$. Quay về, đi một bước lên trên rồi đọc lại: ta được $b$. Nếu một bước mới tới nửa chừng đường kế tiếp thì tính là $\frac12$. Nếu bước ấy sang phía bên kia đường số 0, ngược phía với đường số 1, thì con số mang dấu trừ.

Một ví dụ không nằm trong ba cặp: thanh 1 là $(0;\ 1)$, thanh 2 là $(2;\ 1)$. Một bước lên trên thì tới đúng đường số 1, vậy $b=1$. Một bước sang phải thì xuống dưới đường số 0, cách nửa đường, vậy $a=-\frac12$. Đồng hồ là $-\frac12x+y$. Nó chỉ 1 với $(0;\ 1)$ và chỉ $-1+1=0$ với $(2;\ 1)$.

Thanh 1 luôn là $(1;\ 2)$. Thanh 2 là $(1;\ 1)$ ở cặp A, $(2;\ 0)$ ở cặp B và $(2;\ 4)$ ở cặp C.
:::

Đây là kết quả. Đoán xong hãy đọc.

| Cặp | Thanh 1 | Thanh 2 | Đồng hồ |
|---|---|---|---|
| A | $(1;\ 2)$ | $(1;\ 1)$ | $-x+y$ |
| B | $(1;\ 2)$ | $(2;\ 0)$ | $\frac12y$ |
| C | $(1;\ 2)$ | $(2;\ 4)$ | không có |

Thanh 1 giống nhau ở cả ba cặp, nhưng đồng hồ của nó thì không. Tại $(2;\ 0)$, đồng hồ của cặp A chỉ $-2$, nên không dùng được cho cặp B. Ở cặp C, thanh 2 là thanh 1 kéo hai lần. Đồng hồ nào cũng công bằng với bội, nên số chỉ ở thanh 2 luôn gấp đôi số chỉ ở thanh 1, và nếu số thứ nhất là 1 thì số thứ hai là 2. Hai thanh ấy không phải là một cơ sở, vì thế không có cơ sở đối ngẫu.

### 2. Đồng xu bị lật

Bạn cần bảy đồng xu và một người bạn. Xếp các đồng xu thành hàng và đánh số các chỗ từ 1 đến 7. Mặt ngửa tính là 1, mặt sấp tính là 0, và ta tính trên mặt đồng hồ chỉ có hai giờ. Vậy mỗi đồng hồ đo chỉ cho biết số mặt ngửa là lẻ hay chẵn. Ta dùng ba đồng hồ, mỗi chiếc nhìn bốn chỗ.

| Đồng hồ | Nhìn các chỗ | Giá |
|---|---|---:|
| thứ nhất | 4, 5, 6, 7 | 4 |
| thứ hai | 2, 3, 6, 7 | 2 |
| thứ ba | 1, 3, 5, 7 | 1 |

Các đồng xu ở chỗ 3, 5, 6 và 7, bạn đặt thế nào tùy thích. Sau đó chọn mặt cho các đồng ở chỗ 4, 2 và 1 sao cho cả ba đồng hồ đều chỉ 0, nghĩa là chiếc nào cũng thấy một số chẵn mặt ngửa. Chẳng hạn hàng $0110011$. Bây giờ bạn quay lưng lại, để người kia lật đúng một đồng xu. Bạn không nhìn hàng xu nữa. Với mỗi đồng hồ, người kia nói cho bạn biết đúng một điều: số mặt ngửa ở bốn chỗ của nó là lẻ hay chẵn. Ba câu trả lời ấy có cho bạn biết chỗ của đồng xu không?

![Hình 1. Đồng xu ở chỗ 5 đã bị lật. Chấm màu cam là mặt ngửa, chấm xám là mặt sấp. Đồng hồ thứ nhất và thứ ba thấy một số lẻ mặt ngửa nên chỉ 1.](figs/02-vi.svg)

Có. Lẻ nghĩa là đồng hồ chỉ 1. Hãy cộng giá của những chiếc chỉ 1. Trong hình, chiếc thứ nhất và chiếc thứ ba chỉ 1, mà $4+1=5$. Đó là đồng xu ở chỗ 5.

Vì sao lại được? Những hàng làm cả ba đồng hồ chỉ 0 là một căn phòng như trong câu chuyện thứ tư. Ba đồng hồ này độc lập, vì chỗ 4 chỉ có chiếc thứ nhất nhìn tới, chỗ 2 chỉ có chiếc thứ hai, chỗ 1 chỉ có chiếc thứ ba. Vậy căn phòng có số chiều $7-3=4$, nên trong phòng có $2^4=16$ hàng. Lật một đồng xu là cộng vào hàng ấy một cú đẩy có số 1 ở đúng một chỗ. Với hàng của căn phòng thì cả ba đồng hồ chỉ 0, nên số chỉ của chúng bây giờ là do cú đẩy mà ra. Mà mỗi chỗ lại được một nhóm đồng hồ khác nhau nhìn tới: chỗ 5 có chiếc thứ nhất và thứ ba, chỗ 6 có chiếc thứ nhất và thứ hai, chỗ 7 có cả ba.

Bây giờ cho người kia lật hai đồng xu. Hãy thử với chỗ 5 và chỗ 6. Khi đó các đồng hồ trỏ vào chỗ 3, nơi chẳng ai đụng đến. Danh sách ấy đủ dài cho một lỗi, nhưng quá ngắn cho hai lỗi.

### 3. Quả cam và ba nhát cắt

Một quả cam to chừng nào, tính bằng xen-ti-mét khối? Bạn cần một sợi dây, một cây thước và một con dao, nếu chủ quả cam đồng ý. Quấn dây quanh chỗ to nhất của quả cam rồi đo sợi dây. Với quả cam cao $8$ xen-ti-mét, dây dài khoảng $25{,}1$ xen-ti-mét, ứng với một hình tròn bán kính 4. Bây giờ tưởng tượng ở mỗi độ cao, ta cắt ngang quả cam một nhát. Các mặt cắt là hình tròn. Ở đáy, diện tích là 0, ở giữa là $\pi\cdot4^2\approx50{,}3$, và ở đỉnh lại là 0.

![Hình 2. Bên trái là ba nhát cắt ngang. Ở đỉnh và ở đáy, mặt cắt chỉ là một điểm, ở giữa là một hình tròn. Bên phải là diện tích mặt cắt ở từng độ cao, với các phần một, bốn, một.](figs/03-vi.svg)

Thể tích chính là diện tích dưới đường cong ở bên phải. Muốn thấy điều đó, hãy hình dung quả cam được cắt thành những lát rất mỏng. Thể tích một lát gần bằng diện tích mặt cắt nhân với bề dày. Ở bên phải, lát ấy là một dải hẹp: cao bằng diện tích mặt cắt, rộng bằng bề dày của lát. Ghép mọi dải lại thì đầy phần diện tích dưới đường cong. Kepler đã hình dung các thùng rượu của ông như vậy.

Vậy ta dùng được quy tắc tính sơn của câu chuyện trước. Ở đó bức tường dài 2, và quy tắc là một phần ba của "đầu cộng bốn lần giữa cộng cuối". Với chiều cao $h$ thì quy tắc là

$$\frac h6\,(\text{đầu}+4\cdot\text{giữa}+\text{cuối})$$

Với quả cam, ta được $\frac86\cdot4\cdot50{,}3\approx268$ xen-ti-mét khối. Hãy đoán xem quy tắc đúng đến đâu với hai thứ còn lại trong bảng, rồi dùng nước mà kiểm tra.

| Đồ vật | Chiều cao | Mặt cắt: đáy, giữa, đỉnh | Quy tắc cho |
|---|---:|---|---:|
| quả cam | 8 | 0; 50,3; 0 | 268 |
| cốc, bán kính đáy 3, miệng 4 | 12 | 28,3; 38,5; 50,3 | 465 |
| chai, thân cao 20, cổ cao 10 | 30 | 40; 40; 5 | 1.025 |

Với quả cầu và với chiếc cốc loe đều, quy tắc đúng tuyệt đối. Ở độ cao $x$, mặt cắt của quả cầu này có diện tích $\pi x(8-x)$, còn ở chiếc cốc, bán kính tăng đều nên diện tích cũng có bậc 2. Cái chai thì chẳng hứa điều gì như vậy. Nó chứa $20\cdot40+10\cdot5=850$, thế mà quy tắc cho một số lớn hơn nhiều. Nhưng nếu tính riêng thân chai và riêng cổ chai thì lại đúng.

Muốn kiểm tra quả cam, hãy đổ nước đầy đến miệng một cái bát rồi ấn quả cam chìm xuống. Phần nước tràn ra chính là thể tích của nó. Quả cam thật hơi dẹt, nên bạn sẽ không được đúng 268.

## Câu đố

Mấy câu đầu thì dễ. Đến hai câu cuối, bạn nên kiếm một chiếc xô mà ngồi.

1. Trong các quy tắc sau đây, cái nào là phiếm hàm tuyến tính của cú đẩy $(x;\ y)$: $3x-y$, $x+2$, $x^2$, đồng hồ luôn chỉ 0?
2. Một đồng hồ chỉ 3 với $(2;\ 1)$ và chỉ 1 với $(1;\ 1)$. Nó chỉ mấy với $(5;\ 3)$? Trước hết hãy làm mà không cần công thức của nó.
3. Thanh 1 là $(2;\ 1)$, còn bác thợ lò tìm được thanh 2 là $(1;\ 2)$. Hai đồng hồ của cặp này là gì?
4. Trong không gian mọi $(x;\ y;\ z)$, một căn phòng được làm từ $(1;\ 1;\ 0)$ và $(0;\ 1;\ 1)$. Danh sách của nó gồm những gì?
5. Bảy đồng xu như trong thí nghiệm thứ hai, một đồng đã bị lật hoặc không đồng nào bị lật. Vì sao hai đồng hồ không thể đủ để biết chắc?
6. Một cỗ máy tạo ra $p=x+y$ và $q=x-y$. Đồng hồ nào ở lối ra về nhà thành $x$? Trên mặt đồng hồ chỉ có hai giờ thì có chiếc nào như vậy không?
7. Một tấm biển có 3 hàng 5 cột và hạng bằng 3. Các cú đẩy bị quên có mấy chiều, các đồng hồ bị mất có mấy chiều? Bây giờ ai đó viết tổng của hai hàng đầu xuống dưới làm hàng thứ tư. Điều gì thay đổi?
8. Một bức tường có mép bậc không quá 2, cao 2, 0 và 4 tại $x=0$, 1 và 2. Quy tắc đặt bao nhiêu sơn? Hãy tìm mép tường. Bức tường này có gì lạ?
9. Hai đồng hồ $\varphi$ và $\psi$ trên không gian $V$ đều không bị đóng đinh ở số 0, và chúng chỉ 0 với đúng những cú đẩy như nhau. Hãy chứng tỏ rằng chiếc này là bội của chiếc kia, kể cả trên chiếc kệ vô tận.

::: {.answers}
**Lời giải.**

1. Cái đầu và cái cuối. $x+2$ chỉ 2 với cú đẩy $(0;\ 0)$. $x^2$ chỉ 1 với $(1;\ 0)$ và chỉ 4 với cú đẩy gấp đôi.
2. $(5;\ 3)=2\,(2;\ 1)+(1;\ 1)$, nên nó chỉ $2\cdot3+1=7$. Công thức là $2x-y$, và $10-3=7$.
3. $\frac{2x-y}3$ và $\frac{-x+2y}3$. Chiếc đầu chỉ $\frac{4-1}3=1$ và $\frac{2-2}3=0$, chiếc sau chỉ 0 và 1.
4. Đồng hồ $ax+by+cz$ phải có $a+b=0$ và $b+c=0$. Vậy $b=-a$ và $c=a$. Danh sách gồm $x-y+z$ và các bội của nó, và $2+1=3$.
5. Trên mặt đồng hồ chỉ có hai giờ, hai đồng hồ đo cho nhiều nhất bốn cặp số khác nhau. Nhưng có tám trường hợp, là bảy chỗ và "không đồng nào". Ba đồng hồ có $2^3=8$ bộ ba số chỉ, vừa đủ.
6. $p+q=2x$, nên đó là $\frac12p+\frac12q$. Trên mặt đồng hồ chỉ có hai giờ, $x-y$ cũng chính là $x+y$. Cả hai kim về nhà thành $x+y$, và từ đó chỉ làm ra được $x+y$ và 0. Không có chiếc nào như vậy.
7. Bị quên $5-3=2$ chiều, bị mất $3-3=0$ chiều. Thêm hàng thứ tư thì hạng vẫn là 3, nên vẫn có 2 chiều bị quên như trước. Nhưng bây giờ có $4-3=1$ chiều đồng hồ bị mất: chiếc thứ nhất cộng chiếc thứ hai trừ chiếc thứ tư về nhà thành 0.
8. Nó đặt $\frac{2+0+4}3=2$. Mép tường là $3x^2-5x+2$. Giữa $x=\frac23$ và $x=1$ số này âm, vậy ở đó tường nằm dưới mặt sàn, và quy tắc đã trừ phần ấy đi.
9. Chọn một cú đẩy $v$ có $\varphi(v)=1$. Với mỗi cú đẩy $u$, cú đẩy $u-\varphi(u)v$ làm $\varphi$ chỉ 0, nên cũng làm $\psi$ chỉ 0. Nghĩa là $\psi(u)=\psi(v)\,\varphi(u)$. Hệ số $\psi(v)$ là như nhau với mọi $u$. Chứng minh này không dùng đến cơ sở hay số chiều, nên đúng cả trên chiếc kệ vô tận.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Đồng hồ đo là gì? | Một ánh xạ tuyến tính từ $V$ đến trường $F$ | Đó là hàm trên không gian, không phải vector trong không gian ấy |
| Ai đếm số lần kéo một thanh? | Đồng hồ của cơ sở đối ngẫu, $\varphi_i(b_j)=\delta_{ij}$ | Nó thuộc về cả cơ sở, không thuộc riêng một thanh |
| Ai đọc ai? | $\operatorname{ev}_v(\varphi)=\varphi(v)$, và $V^{**}=V$ | Chỉ khi số chiều hữu hạn. Giữa $V$ và $V^{*}$ thì phải chọn một cơ sở |
| Làm sao tả căn phòng từ bên ngoài? | Bằng $W^0$, với $\dim W+\dim W^0=\dim V$ | Danh sách không phải là không gian vuông góc |
| Làm sao đọc lối ra ngay ở lối vào? | $T'(\psi)=\psi\circ T$, với ma trận chuyển vị | Chạy ngược không phải là hoàn lại |
| Vì sao đếm hàng và đếm cột bằng nhau? | $\operatorname{rank}T'=m-(m-r)=r$ | Hạng có thể phụ thuộc vào trường |
| Cần mấy giá trị để biết một đường cong? | $n+1$ giá trị cho bậc không quá $n$ | Không có lời hứa về bậc thì bao nhiêu giá trị cũng thiếu |

::: {.verse}
**Tối nghỉ**

| Một giờ rồi lại hai giờ,
| Bác ngồi trên chiếc xô chờ gì đây?
| Người ta nghỉ, bác khoanh tay,
| Nghĩ xem được nghỉ tối nay làm gì.
|
| Chợt ai đẩy máy rầm rì,
| Một cây kim nhỏ nhích đi từng phần.
| Bác nhìn, đọc số một lần,
| Tự nhiên buổi tối mười phân vẹn mười.
:::

## Cánh cửa tiếp theo

Rốt cuộc quả cam cũng được ăn, và phần nhiều là vào bụng người chủ. Rồi bác ghi số lấy áo khoác định về nhà. Nhưng trên đường ra có Số Tám, cỗ máy tám mặt số, và bác dừng lại trước nó.

Mỗi nhịp, mọi mặt số mới đều được tính từ các mặt số cũ. Trong câu chuyện thứ sáu, các đồng hồ đã cho ta biết chúng được tính từ những mặt nào. Mặt mới số 1 về nhà thành mặt cũ số 2, mặt mới số 5 thành mặt cũ số 6 mang dấu trừ, và cứ thế. Alice lấy phấn vẽ tất cả lên sàn. Từ mỗi mặt số, cô vẽ mũi tên đến những mặt số mà nó hỏi.

![Hình 3. Mỗi mặt số mới hỏi những mặt số nào? Mặt số 5 và 6 chỉ hỏi lẫn nhau. Mặt số 3 và 4 không hỏi ai, vì sau một nhịp chúng luôn chỉ 0.](figs/04-vi.svg)

Nét phấn làm hiện ra bốn hòn đảo. Mặt số 1 hỏi mặt số 2, mặt số 2 hỏi mặt số 3. Mặt số 4 chỉ có một mình. Mặt số 5 và 6 hỏi lẫn nhau. Mặt số 7 hỏi mặt số 8, còn mặt số 8 hỏi mặt số 7 và hỏi chính mình. Không mũi tên nào đi từ đảo này sang đảo khác.

Chẳng nói chẳng rằng, bác ghi số trùm áo khoác lên các mặt số từ 1 đến 4, rồi lấy mũ và vỏ cam che 7 và 8. Chỉ còn hai mặt số nhìn thấy được. Oliver cho máy chạy một nhịp, hai nhịp, mười nhịp, và lần nào Alice cũng nói trước được hai mặt ấy sẽ chỉ mấy. Cô không cần đến những mặt kia.

Mỗi đồng hồ chỉ nhìn thấy một con số, và chúng đã kể cho ta nhiều điều. Nhưng ở đây có hai mặt số sống như thể sáu mặt kia không hề tồn tại. Đó là chuyện may, nhờ ai đó xếp các mặt số khéo đến thế? Hay trong cỗ máy nào cũng có một phần không bao giờ hỏi các phần khác điều gì?
