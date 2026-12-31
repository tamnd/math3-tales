---
title: Bình phương của độ trễ
form: 2
quote: Tuần này tôi một lần sớm nửa giờ, một lần muộn nửa giờ. Văn phòng cảng cộng lại rồi bảo là tôi vẫn chưa đúng giờ lần nào.
by: Người lái tàu muối
---

Đến chiều thì trong giày Oliver đã có muối, và một trong bốn cái thùng của cậu không còn thấy đâu dưới đống túi.

Tàu muối nộp phí cho cảng bằng muối. Quy tắc rất ngắn: lấy độ trễ tính bằng giờ, nhân với chính số ấy, ra bao nhiêu thì nộp bấy nhiêu bao. Muộn một giờ là một bao, muộn nửa giờ là $\tfrac12\cdot\tfrac12=\tfrac14$ bao. Ai đến sớm cũng phải nộp, vì lúc ấy bến còn chưa trống. Oliver được giao cất phí của 200 chuyến tàu muối gần đây, mỗi chuyến một túi, và cậu đã đóng bốn cái thùng: thùng cho phí không quá $\tfrac14$ bao, không quá $\tfrac12$, không quá $\tfrac34$ và không quá 1. Mỗi thùng chứa được 50 túi. Bởi tàu vào bến lúc nào cũng được, từ sớm một giờ đến muộn một giờ, không thời điểm nào hơn thời điểm nào. Vậy thì, cậu nghĩ, cũng không mức phí nào hơn mức phí nào.

| Phí, tính bằng bao | không quá 1/4 | hơn 1/4, không quá 1/2 | hơn 1/2, không quá 3/4 | hơn 3/4, không quá 1 |
|---|---:|---:|---:|---:|
| Số túi | 100 | 41 | 32 | 27 |

![Hình 1. Bốn thùng của Oliver, mỗi thùng chứa 50 túi. Thùng đầu nhận 100 túi.](figs/01-vi.svg)

## Quay về với độ trễ

Con tàu không có lỗi gì. Nhưng con tàu chỉ rút ra độ trễ. Phí được làm ra sau đó, theo một quy tắc không còn gì ngẫu nhiên. Vì thế từ mỗi mức phí, ta có thể quay ngược về những độ trễ sinh ra mức phí ấy.

Khi nào tàu nộp không quá $\tfrac14$ bao? Khi tàu muộn không quá nửa giờ, hoặc sớm không quá nửa giờ. Đó là trọn một giờ, từ 3 giờ 40 đến 4 giờ 40, trong hai giờ từ 3 giờ 10 đến 5 giờ 10. Một nửa số chuyến tàu đi vào thùng thứ nhất.

Với thùng thứ hai, ta cần những độ trễ có bình phương hơn $\tfrac14$ và không quá $\tfrac12$. Căn bậc hai của $\tfrac12$ là khoảng 0,707, và 0,707 giờ là 42,4 phút. Vậy đó là những chuyến lệch giờ từ 30 đến 42,4 phút, mỗi phía chỉ có 12,4 phút.

| Phí, tính bằng bao | Số phút sớm hoặc muộn | Tổng số phút của hai phía | Xác suất |
|---|---|---:|---:|
| không quá 1/4 | 0 đến 30 | 60 | 0,5 |
| hơn 1/4, không quá 1/2 | 30 đến 42,4 | 24,9 | 0,207 |
| hơn 1/2, không quá 3/4 | 42,4 đến 52 | 19,1 | 0,159 |
| hơn 3/4, không quá 1 | 52 đến 60 | 16,1 | 0,134 |

![Hình 2. Phía trên là hai giờ mà tàu có thể vào bến. Phía dưới là phí. Các mảnh cùng màu thuộc về nhau: những mảnh phí bằng nhau đến từ những mảnh thời gian dài ngắn khác hẳn nhau.](figs/02-vi.svg)

Với 200 chuyến, các xác suất này cho 100, khoảng 41, khoảng 32 và khoảng 27 túi. Mấy cái thùng đã đếm đúng.

## Cách chắc chắn

Giờ ta làm cho mọi mức phí cùng một lúc. Gọi $X$ là độ trễ tính bằng giờ và $Y=X^2$ là phí tính bằng bao. Lấy một số $y$ từ 0 đến 1 và hỏi như ở truyện 3.3: xác suất để phí không quá $y$ là bao nhiêu? Phí không quá $y$ khi độ trễ nằm giữa $-\sqrt y$ và $\sqrt y$. Quãng này dài $2\sqrt y$ giờ, và xác suất trải trên đó với độ dày $\tfrac12$ tính cho mỗi giờ. Vậy hàm phân phối của phí là

$$F_Y(y)=2\sqrt y\cdot\tfrac12=\sqrt y$$

![Hình 3. Quy tắc vẽ thành đường cong. Dưới độ cao 1/4 là mọi độ trễ từ sớm nửa giờ đến muộn nửa giờ.](figs/03-vi.svg)

Thử với $y=\tfrac14$: căn bậc hai là $\tfrac12$, đúng là thùng thứ nhất. Từ truyện 3.5 ta đã biết cách lấy độ dày từ $F_Y$: đó là độ dốc, tức là đạo hàm. Tập N1 cho đạo hàm của $\sqrt y$ là

$$f_Y(y)=\frac1{2\sqrt y}\qquad\text{với } 0<y<1$$

Tại $y=1$, độ dày là $\tfrac12$ tính cho một bao; tại $\tfrac14$ là 1; tại $\tfrac1{100}$ đã là 5. Càng gần số 0, độ dày càng lớn, vượt qua mọi con số. Vậy mà hũ xác suất không cạn ở đó, vì diện tích từ 0 đến $y$ chỉ bằng $\sqrt y$, và số này nhỏ dần cùng với $y$.

![Hình 4. Độ dày của phí. Phần tô đậm, từ 0 đến 1/4, có diện tích 1/2, dù chỉ chiếm một phần tư bề ngang.](figs/04-vi.svg)

Cách chắc chắn bao giờ cũng đi như thế: trước hết hỏi "có không quá $y$ không?", rồi tìm mọi $x$ ứng với câu trả lời có, rồi tính xác suất của chúng, và cuối cùng mới lấy độ dốc. Muốn vậy, tập hợp các $x$ ấy phải là một tập hợp mà ta được phép hỏi. Điều đó đúng nếu quy tắc không có bước nhảy nào, và cũng đúng nếu quy tắc chỉ toàn đi lên, hoặc chỉ toàn đi xuống. Sách toán chứng minh cả hai.

::: {.verse}
**Bốn chiếc thùng**

| Cậu đem đóng bốn thùng to,
| Năm mươi túi muối chia cho mỗi phần.
| Nửa giờ, lấy nửa hai lần,
| Một phần tư đó là phần phải đong.
|
| Sớm hay muộn cũng tính cùng,
| Một giờ trọn vẹn dồn chung thùng đầu.
| Một giờ còn lại về đâu?
| Ba thùng phía cuối chia nhau, chưa đầy.
:::

## Cách ngắn, và những thứ bị rơi mất

Oliver chê cách chắc chắn dài quá. Phí $y$ đến từ độ trễ $\sqrt y$. Ở đó độ dày là $\tfrac12$. Vậy độ dày của phí cũng là $\tfrac12$. Xong.

Có một phép thử nhanh cho chuyện này. Phí đi từ 0 đến 1, và nếu chỗ nào cũng dày $\tfrac12$ thì diện tích là $\tfrac12$. Một nửa xác suất đã biến mất. Alice hỏi cậu để nửa ấy ở đâu, và cậu ngó vào giày.

Cậu đã làm rơi hai thứ. Thứ nhất dễ tìm: phí $y$ đến từ *hai* độ trễ, $\sqrt y$ và $-\sqrt y$. Cậu đã quên hết những chuyến tàu đến sớm. Nhưng tính cả chúng thì chỗ nào cũng được 1, và thùng thứ nhất vẫn sẽ chỉ có 50 túi. Thứ hai nằm kín hơn, và muốn thấy thì ta cần một chiếc đồng hồ.

Người lái tàu muối có chiếc đồng hồ từng rơi vào nước muối. Từ đó kim chạy nhanh gấp đôi, và đúng lúc 4 giờ 10 thì đồng hồ chỉ 5 giờ 10. Với độ trễ $x$ giờ, đồng hồ báo độ trễ $2x+1$. Ổ bánh thật đi từ $-1$ đến 1, dài hai giờ. Trên đồng hồ, ổ bánh đi từ $-1$ đến 3, dài bốn giờ. Nhưng mứt thì vẫn chừng ấy. Trải ra gấp đôi chiều dài, lớp mứt chỉ còn dày một nửa: $\tfrac14$ thay cho $\tfrac12$.

![Hình 5. Cùng một lượng mứt trên ổ bánh thật và trên ổ bánh của chiếc đồng hồ ngấm nước. Dài gấp đôi, dày một nửa, diện tích như cũ.](figs/05-vi.svg)

**Quy tắc nào kéo dãn thì làm mứt mỏng đi. Quy tắc nào ép lại thì làm mứt dày lên.** Chiếc đồng hồ kéo dãn mọi chỗ như nhau. Phép bình phương thì không. Quanh độ trễ 0, phép này ép rất mạnh: mọi độ trễ không quá 6 phút, tức một phần mười giờ, đều có phí không quá $\tfrac1{100}$ bao. Ra phía ngoài xa thì lại kéo dãn.

![Hình 6. Những độ trễ cách nhau một quãng bằng nhau và phí của chúng. Gần số 0, các mức phí chen chúc.](figs/06-vi.svg)

Ở gần mức phí $y$ thì ép hay dãn bao nhiêu? Lấy một mảnh phí ngắn, từ 0,25 đến 0,26. Những độ trễ ứng với nó đi từ 0,5 đến 0,5099, dài 0,0099. Vậy ở đây một bước của phí cần một bước dài gần bằng thế của độ trễ, và hệ số là khoảng 1. Nói chung, hệ số ấy là độ dốc của đường về $\sqrt y$, tức là $\tfrac1{2\sqrt y}$, và tại $\tfrac14$ thì bằng đúng 1. Giờ không còn thiếu gì nữa, một phần cho các chuyến muộn và một phần cho các chuyến sớm:

$$\tfrac12\cdot\tfrac1{2\sqrt y}+\tfrac12\cdot\tfrac1{2\sqrt y}=\tfrac1{2\sqrt y}$$

Cách chắc chắn cũng đã nói đúng như vậy.

## Khi mỗi mức phí chỉ có một độ trễ

Nếu quy tắc $g$ cho những giá trị khác nhau với những $x$ khác nhau thì chỉ có một đường về. Gọi đường về ấy là $h$; ở trường, đó là hàm ngược. Khi đó cách ngắn gọn lại thành một dòng: độ dày ở nơi ta từ đó đến, nhân với hệ số của đường về.

$$f_Y(y)=f_X(h(y))\cdot|h'(y)|$$

Hai vạch đứng quanh $h'(y)$ là giá trị tuyệt đối: bỏ dấu trừ đi, vì quy tắc cũng có thể đổi trái thành phải. Với chiếc đồng hồ, $h(y)=\tfrac{y-1}2$ có độ dốc $\tfrac12$, và $\tfrac12\cdot\tfrac12=\tfrac14$. Với phép bình phương, ta chỉ được dùng dòng này cho riêng từng phía, rồi phải cộng lại.

Với các cột thì còn dễ hơn. Cột không có bề rộng, nên chẳng có gì để kéo dãn. Có dạo, trưa nào người lái đò cũng đặt ra đúng một chiếc đệm, bất kể ai sẽ đến, và Oliver ghi lại bình phương của số đệm bị lệch, $(x-1)^2$, khi có $x$ khách. Có 1 khách thì được 0, có 3 khách thì được 4, còn 0 khách và 2 khách đều cho 1. Hai cột ấy chồng lên nhau: $\tfrac18+\tfrac38=\tfrac48$.

| Số khách | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Xác suất | 1/8 | 3/8 | 3/8 | 1/8 |
| Bình phương của số đệm lệch | 1 | 0 | 1 | 4 |

![Hình 7. Những cột rơi vào cùng một số thì cộng lại.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Cách chắc chắn, và những điều cách ngắn không được quên.](figs/08-vi.svg)

Cuối buổi, Alice thử một quy tắc lạ hơn. Cô lấy một số công bằng $U$ giữa 0 và 1, không chỗ nào hơn chỗ nào, rồi tính $-\ln U$, trong đó $\ln$ là đường về của $e^x$. Số này không quá $y$ khi $U$ ít nhất là $e^{-y}$, và điều đó có xác suất $1-e^{-y}$. Thế là ổ bánh phẳng đã biến thành ổ bánh dài vô tận của truyện 3.5, với $\lambda=1$, dày ở đầu và mỏng dần về phía xa.

Cô xoay cây bút chì giữa mấy ngón tay. Nếu một quy tắc khéo chọn làm được *điều ấy* từ một số công bằng, thì có quy tắc nào làm ra được cả một con tàu dầu đèn không, đủ cả dây xích, sương mù và một phần tư số chuyến vào bến đúng giờ?

## Bí mật toán học

> Cho $X$ là một biến ngẫu nhiên và $Y=g(X)$, trong đó quy tắc $g$ liên tục hoặc chỉ đi theo một chiều. Khi đó $Y$ là một biến ngẫu nhiên, và ta tìm phân phối của $Y$ bằng
>
> $$F_Y(y)=\mathbb P(g(X)\le y).$$
>
> 1. Nếu $X$ có hàm mật độ và $Y=aX+b$ với $a>0$ thì $f_Y(y)=\frac1a\,f_X\!\left(\frac{y-b}a\right)$.
> 2. Cho $X$ có hàm mật độ liên tục trên một khoảng mở $I$ và bằng 0 ở ngoài $I$. Cho $g$ có đạo hàm liên tục và không bao giờ bằng 0 trên $I$, và gọi $h$ là hàm ngược. Khi đó $f_Y(y)=f_X(h(y))\,|h'(y)|$ với mỗi $y$ mà $g$ đạt tới từ $I$, và bằng 0 với các $y$ khác.
> 3. Nếu $X$ rời rạc thì $\mathbb P(Y=y)$ là tổng của mọi $\mathbb P(X=x)$ có $g(x)=y$.

Cách đọc các kí hiệu: $F_Y$ và $f_Y$ là hàm phân phối và hàm mật độ của $Y$; chữ nhỏ ở dưới chỉ cho biết hàm ấy là của ai. $|h'(y)|$ là giá trị tuyệt đối của độ dốc của đường về. Nếu $g$ đạt tới một giá trị từ nhiều phía thì dòng 2 không dùng được. Khi đó hãy dùng $F_Y$, hoặc cắt $I$ thành từng mảnh rồi cộng lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc làm đổi độ dày | Một thùng tràn, ba thùng vơi | Không vội tin chữ "như nhau" sau một phép tính |
| Cách chắc chắn | Mỗi thùng một dải thời gian | Tìm phân phối với mọi quy tắc |
| Hai đường về | Sớm nửa giờ, muộn nửa giờ | Không bỏ sót phần nào |
| Kéo dãn | Chiếc đồng hồ ngấm nước | Bánh dài hơn, mứt mỏng hơn |
| Thử bằng diện tích | Một nửa xác suất biến mất | Phát hiện hàm mật độ sai chỉ bằng một dòng |
| Các cột gặp nhau | Thừa đệm và thiếu đệm | Làm việc ấy với số nguyên |

## Thử nghĩ xem

1. Oliver muốn giữ bốn thùng, mỗi thùng 50 túi. Cậu phải đặt ranh giới giữa các mức phí ở đâu?
2. Viên quản lý cảng đổi quy tắc. Giờ phí bằng chính độ trễ, bỏ dấu đi: sớm hay muộn nửa giờ đều nộp nửa bao. Bây giờ phí nào cũng như nhau chưa?
3. $X$ nằm giữa 0 và 1, không chỗ nào hơn chỗ nào. Hàm mật độ của $3X+2$ là gì?

::: {.answers}
**Lời giải.** 1. Mỗi thùng phải nhận một phần tư số chuyến, nên $\sqrt y$ phải là $\tfrac14$, $\tfrac12$ và $\tfrac34$. Các ranh giới là $\tfrac1{16}$, $\tfrac14$ và $\tfrac9{16}$ bao. 2. Rồi. Không quá $y$ nghĩa là độ trễ từ $-y$ đến $y$, và điều này có xác suất $2y\cdot\tfrac12=y$. Độ dốc ở đâu cũng bằng 1. Vẫn có hai đường về, nhưng không có gì bị kéo dãn hay ép lại. 3. Số ấy nằm giữa 2 và 5, và ổ bánh dài gấp ba. Vậy hàm mật độ là $\tfrac13$ ở đó và 0 ở nơi khác.
:::

## Ghi chú lịch sử

**Mặt trời sáng nhất ở đâu?** Ta có thể vẽ ánh sáng mặt trời thành đường cong theo bước sóng, hoặc thành đường cong theo tần số. Tần số bằng một số cố định chia cho bước sóng, nên đó là cùng một ánh sáng với một quy tắc khác. Với một vật nóng sáng ở 5800 độ trên thang Kelvin, gần bằng độ nóng của bề mặt mặt trời, đường cong thứ nhất có đỉnh ở bước sóng khoảng 500 nanômét, ngay giữa vùng ánh sáng nhìn thấy. Đường cong thứ hai có đỉnh ở 880 nanômét, trong vùng hồng ngoại mà không mắt người nào thấy. Cả hai đều đúng. Đỉnh của một hàm mật độ phụ thuộc vào đơn vị ta dùng để đo. Chỉ có diện tích là khớp nhau.

*Nguồn: J. M. Marr và F. P. Wilkin, "A better presentation of Planck's radiation law", American Journal of Physics 2012, arXiv:1109.3822, đọc ngày 31 tháng 12 năm 2026.*
