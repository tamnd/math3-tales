---
title: Đọc ngược đường cong
form: 2
quote: "Trà đến lúc nào thì uống lúc ấy. Quý khách muốn uống trà lúc năm giờ xin vui lòng muốn muộn hơn."
by: "Bảng thông báo trong khách sạn của ông Bodmur"
---

Buổi tối thứ hai, ông Bodmur mời một trăm vị khách không có thật. Họ dễ tính vô cùng, chẳng đòi khăn tắm, cũng chẳng cần phòng ngủ. Ông chỉ muốn biết mỗi vị sẽ phải đợi trà bao lâu.

Với khách thật thì ông biết rõ, vì đã ghi giờ giấc suốt nhiều năm. Trà ở nhà ông không nhớ ai đã đợi bao lâu: người ngồi đợi nãy giờ, tính trung bình, còn phải đợi lâu y như người vừa bước vào. Ở Chương 6, đó là dấu hiệu của phân phối mũ. Khi thời gian đợi trung bình là $10$ phút, phần khách còn phải đợi sau $t$ phút là $e^{-t/10}$. Những người khác đã có trà.

| Số phút kể từ khi vào | Còn đợi, trên 100 khách | Đã có trà, trên 100 khách |
|---:|---:|---:|
| 5 | 61 | 39 |
| 10 | 37 | 63 |
| 20 | 14 | 86 |
| 30 | 5 | 95 |

Cạnh bảng này là dãy số công bằng của cái máy: $0{,}0164$, $0{,}2294$, $0{,}7712$, vân vân. Mỗi số phải trở thành một vị khách với một khoảng thời gian đợi.

## Oliver kéo giãn các con số

Mực chưa khô Oliver đã làm xong. Số công bằng chạy từ $0$ đến $1$, cậu bèn nhân tất cả với $20$, thế là có những khoảng đợi từ $0$ đến $20$ phút. Trung bình cũng khớp, vì điểm giữa của $0$ và $20$ là $10$. Cậu tự thưởng cho mình một tách trà.

![Hình 1. Trên 100 khách, bao nhiêu người đã có trà sau từng ấy phút. Màu cam là khách của Oliver, màu xanh là khách của khách sạn.](figs/01-vi.svg)

Cô bé Alice đặt các khoảng đợi của cậu cạnh cái bảng. Trong đám khách của Oliver, không ai đợi quá $20$ phút. Ở khách sạn thật thì cứ $100$ người có $14$ người như thế, và chính họ là những người viết thư phàn nàn cho ban quản lý. Đúng trung bình chưa phải là đúng phân phối. Oliver đã chia cho mỗi phút một phần khách bằng nhau, còn ấm trà thì không chia như vậy.

## Hàng người trên cầu thang

Alice làm ngược lại. Cô tưởng tượng một trăm vị khách đứng trên cầu thang, mỗi người một bậc, theo thứ tự ai được uống trà trước thì đứng thấp hơn. Người có trà đầu tiên đứng dưới cùng, người có trà sau chót đứng trên cùng. Bây giờ chẳng cần nghĩ ra khoảng thời gian nào. Chỉ cần chọn một vị khách, mà chọn khách thì ai cũng có khả năng được chọn như ai. Việc ấy số công bằng làm được.

![Hình 2. Mười trong số một trăm vị khách trên cầu thang, mỗi người mang số phút mình đã đợi. Càng lên cao, số phút càng tăng nhanh.](figs/02-vi.svg)

Số $0{,}2294$ bảo rằng: hãy đi lên cho đến khi $22{,}94$ phần trăm khách ở phía dưới bạn. Người đứng ở đó đã đợi bao lâu? Đường cong của số khách đã có trà biết. Đó vẫn là cái cầu thang ấy, vẽ cho đông khách đến mức không còn thấy từng bậc. Với mỗi thời điểm, đường cong cho biết bao nhiêu khách đã có trà, và ta chỉ việc đọc ngược lại. Ta lên đến độ cao $0{,}2294$, đi ngang cho đến khi gặp đường cong, rồi nhìn xuống.

![Hình 3. Từ độ cao 0,2294 đi ngang đến đường cong rồi xuống 2,6 phút. Số 0,7712 dẫn đến 14,7 phút.](figs/03-vi.svg)

Dưới ấy là $2{,}6$ phút. Ở đây ta còn tính được. Đường cong có độ cao $1-e^{-t/10}$, và độ cao ấy phải bằng $0{,}2294$. Vậy ta tìm thời điểm $t$ sao cho

$$ e^{-t/10}=1-0{,}2294=0{,}7706. $$

Lôgarit trả lời câu hỏi: $e$ mũ bao nhiêu thì ra số này? Với $0{,}7706$, câu trả lời là $-0{,}2606$. Vậy

$$ -\frac{t}{10}=\ln 0{,}7706=-0{,}2606,\qquad t=2{,}606. $$

Với số công bằng $u$ bất kỳ, hai dòng ấy cho $t=-10\ln(1-u)$.

| Số công bằng | 0,0164 | 0,2294 | 0,7712 | 0,1653 |
|---|---:|---:|---:|---:|
| Số phút đợi trà | 0,2 | 2,6 | 14,7 | 1,8 |

## Vì sao làm thế là đúng

Một cách làm ra các con số chẳng có giá trị gì, chừng nào ta chưa biết chúng có đúng phân phối hay không. Vậy hãy chọn một mốc, chẳng hạn $10$ phút. Khi nào thì vị khách của ta có trà trong vòng $10$ phút? Đường cong đi lên, nên độ cao thấp hơn thì dẫn đến thời điểm sớm hơn. Tại mốc $10$ phút, đường cong có độ cao $0{,}632$. Mọi độ cao từ $0{,}632$ trở xuống dẫn đến $10$ phút hoặc ít hơn, mọi độ cao trên $0{,}632$ dẫn đến nhiều hơn.

![Hình 4. Các độ cao từ 0,632 trở xuống ứng với những khách đợi không quá 10 phút. Đoạn độ cao này dài đúng bằng độ cao của đường cong.](figs/04-vi.svg)

Một số công bằng rơi vào phần dưới $0{,}632$ với xác suất $0{,}632$. Vậy vị khách của ta có trà trong vòng $10$ phút với xác suất $0{,}632$, y như ở khách sạn. Với mọi mốc khác cũng nói được như thế, mà biết xác suất cho mọi mốc là biết cả phân phối. Lý lẽ này chẳng dính gì đến trà. Đường cong nào cho biết tại mỗi mốc đã có bao nhiêu phần nằm từ đó trở xuống thì cũng đọc ngược được như thế.

::: {.verse}
**Người khách trên cầu thang**

| Đừng đòi con số trả lời
| Trà sôi mấy phút, khách ngồi bao lâu.
| Hỏi xem khách đứng ở đâu,
| Rồi leo đúng bậc, gật đầu bước ngang.
| Đến đường cong, chớ vội vàng,
| Cúi nhìn xuống trục, thấy hàng số ghi.
| Bao nhiêu phút, cứ đọc đi:
| Người trên bậc ấy đợi y chừng này.
:::

## Chỗ nào khách chen chúc

Rồi họ cho máy chạy. Sau $1000$ vòng quay có $1000$ vị khách, và Alice vẽ cho mỗi hai phút một cột. Bên trái cột cao, bên phải cột thấp, tuy bản thân các số công bằng chẳng ưu ái chỗ nào.

![Hình 5. Thời gian đợi của 1000 khách trên giấy với số khởi đầu 2100, chia thành từng khúc hai phút. Đường kẻ cho biết số người dự kiến theo phân phối. Trục dừng ở phút 40, nên 13 vị khách đợi lâu hơn không có trong hình.](figs/05-vi.svg)

Đó là việc của đường cong. Chỗ nào đường cong dốc, nhiều độ cao dẫn đến gần như cùng một thời điểm. Chỗ nào đường cong thoải, ít độ cao bị rải ra trên nhiều phút.

| Độ cao | Dẫn đến phút thứ | Trải ra trên bao nhiêu phút |
|---|---|---:|
| 0 đến 0,1 | 0 đến 1,05 | 1,05 |
| 0,4 đến 0,5 | 5,11 đến 6,93 | 1,82 |
| 0,8 đến 0,9 | 16,09 đến 23,03 | 6,93 |

Mỗi hàng trong bảng này chứa một phần mười số khách. Ở hàng đầu họ chen nhau trong chừng một phút, ở hàng cuối họ có gần bảy phút.

Trong $1000$ khách có $665$ người uống được trà trong vòng $10$ phút. Theo phân phối thì dự kiến có $632$ người, và Chương 5 cho biết độ lệch chuẩn của một số đếm như thế: $\sqrt{1000\cdot0{,}632\cdot0{,}368}$, chừng $15$. Vậy là họ lệch $33$ người, hơn hai lần độ lệch chuẩn, và Oliver đòi ngay một số khởi đầu khác. Alice chỉ tay lên tường. Lệch từ $33$ người trở lên, thừa hay thiếu cũng tính, thì chừng ba mươi buổi tối gặp một lần. Ai vứt những buổi tối như thế đi thì không còn thấy may rủi làm việc ra sao nữa. Buổi tối đầu tiên vẫn được tính, lệch bao nhiêu để nguyên bấy nhiêu.

## Ấm trà có sẵn

Chủ nhật thì còn phải biết thêm một điều. Với xác suất $\frac14$, một ấm trà đã pha sẵn, và khách đợi $0$ phút. Nếu không thì mọi việc như trước. Khi ấy đường cong của những khách đã có trà không bắt đầu từ dưới cùng. Ngay tại phút $0$, đường cong nhảy vọt lên $\frac14$.

![Hình 6. Đường cong của ngày Chủ nhật. Mọi độ cao từ 0,25 trở xuống dẫn đến 0 phút, số 0,7712 dẫn đến 11,9 phút.](figs/06-vi.svg)

Vậy phải làm gì với $0{,}2294$, khi đường ngang của số này chỉ gặp bước nhảy? Hãy nghĩ đến cầu thang: $25$ phần trăm khách ở dưới cùng đều đợi $0$ phút, và vị khách này là một trong số họ. Nói chung thì quy tắc là: lấy thời điểm nhỏ nhất mà tại đó đường cong đã đạt ít nhất độ cao $u$. Theo quy tắc này, mỗi bước nhảy thành một giá trị duy nhất, và xác suất của giá trị ấy bằng chiều cao của bước nhảy. Con xúc xắc là sáu bước nhảy, mỗi bước $\frac16$, ở giữa không có gì, còn những chiếc ghế hôm qua là tám bước nhảy.

Đến buổi tối cuối cùng, ta sẽ cần cả đường về, từ thời gian ngược lên độ cao. Với trà ngày thường thì được: mỗi khoảng đợi ứng với đúng một độ cao, và từ các khoảng đợi ta lại có những số công bằng. Với Chủ nhật thì không, vì $0$ phút có thể đến từ bất cứ độ cao nào tới $\frac14$. Đường cong phải không có bước nhảy.

## Con đường đã đi

![Hình 7. Từ một số công bằng đến một khoảng thời gian đợi.](figs/07-vi.svg)

Đọc ngược thì cũng phải trả giá: phải có người biết đường cong và biết cách đọc. Với trà thì một phép lôgarit là đủ. Với ngọn đồi ở Chương 6, tức là đường cong chuẩn, thì không có công thức nào như thế, và ta sẽ đi vòng qua ngọn đồi vào một buổi tối khác.

Trong lúc đó ông Bodmur đã tìm được cây kéo và một tờ giấy gói hàng. Ông cắt ra một con cọp nhỏ, và bây giờ con cọp đứng trên cái khay có vẽ năm chốn của thị trấn. Con cọp cần biết chốn tiếp theo, hết lần này đến lần khác, mỗi lần chỉ từ một số công bằng. Đường cong của con cọp có năm bước nhảy. Có phải lần nào cũng leo cầu thang từ bậc dưới cùng, hay có lối nào ngắn hơn?

## Bí mật toán học

Gọi $F(x)$ là xác suất để một giá trị ngẫu nhiên không vượt quá $x$. Với $0<u<1$, gọi $F^{-1}(u)$ là số $x$ nhỏ nhất thỏa mãn $F(x)\ge u$. Đó là phân vị của Chương 3.

> **Từ số công bằng đến mọi phân phối:** nếu $U$ có phân phối đều trên khoảng từ $0$ đến $1$ thì $X=F^{-1}(U)$ có hàm phân phối $F$.
>
> **Lý do:** $F^{-1}(u)\le x$ khi và chỉ khi $u\le F(x)$, do đó
>
> $$P(X\le x)=P(U\le F(x))=F(x).$$
>
> **Thời gian đợi với trung bình $m$:** $F(t)=1-e^{-t/m}$ và $F^{-1}(u)=-m\ln(1-u)$.
>
> **Đường về:** nếu $F$ không có bước nhảy thì $F(X)$ có phân phối đều trên khoảng từ $0$ đến $1$.

Hãy đọc $F^{-1}(u)$ là "lên đến độ cao $u$ rồi từ đường cong nhìn xuống". Ký hiệu này không có nghĩa là lấy $1$ chia cho $F$. Số $x$ nhỏ nhất tồn tại là vì $F$ liên tục phải. Lý do ở trên mới chỉ nói cho đường cong luôn đi lên. Truyện 3.7 chứng minh cả cho trường hợp có bước nhảy và có đoạn nằm ngang, và chứng minh luôn đường về. Nếu máy đưa ra $u=0$ thì ta bỏ và lấy số tiếp theo, vì ở đây $0$ không có phân vị.

Một cái máy có hữu hạn trạng thái thì thiếu những vị khách ở tận trên cùng. Số lớn nhất mà máy của giáo sư đưa ra là $1-\frac1{2147483647}$, và số ấy cho $215$ phút. Khách trên giấy không bao giờ đợi lâu hơn thế, còn khách thật thì có thể.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân vị | Vị khách trên cầu thang ở độ cao $u$ | Làm ra mọi phân phối từ một số công bằng |
| Hai câu hỏi cùng một câu trả lời | Độ cao dưới đường cong, thời gian trước mốc | Hiểu vì sao phân phối đúng |
| Dốc và thoải | Nhiều độ cao dồn vào một phút | Thấy các giá trị chen nhau ở đâu |
| Bước nhảy | Ấm trà có sẵn | Một giá trị có xác suất của riêng mình |
| Đường về | Từ thời gian lên độ cao | Kiểm tra một phân phối không có bước nhảy bằng cách kiểm tra số công bằng |

## Thử nghĩ xem

1. Trong một giờ tới, ông Bodmur sẽ đóng cửa sân thượng vào một lúc nào đó. Xác suất để cửa đóng trong vòng $x$ giờ là $x^2$, với $x$ từ $0$ đến $1$. Thời điểm nào ứng với $u=0{,}49$?
2. Cách của Alice cho trung vị, tức là $u=0{,}5$, của trà ngày thường bằng bao nhiêu? Vì sao trung vị nhỏ hơn trung bình $10$ phút?
3. Oliver dùng $t=-10\ln u$ thay cho $-10\ln(1-u)$. Các khoảng đợi của cậu có sai không?

::: {.answers}
**Lời giải.** 1. Ta tìm $x^2=0{,}49$, vậy $x=0{,}7$ giờ, tức là $42$ phút. 2. Ta được $-10\ln 0{,}5$, khoảng $6{,}9$ phút. Đến lúc ấy một nửa số khách đã có trà. Vài người đợi rất lâu kéo trung bình lên, nhưng không làm xê dịch người đứng giữa cầu thang. 3. Không sai. Nếu $u$ là số công bằng thì $1-u$ cũng công bằng. Từng vị khách nhận một khoảng đợi khác, nhưng phân phối vẫn thế.
:::

## Ghi chú lịch sử

**Ý tưởng của Stan.** Năm 1947, John von Neumann viết thư cho Stanislaw Ulam, người mà bạn bè gọi là Stan. Ông mô tả hai cách làm ra những phân phối khác từ các số ngẫu nhiên phân phối đều. Cách thứ nhất dùng hàm ngược, và chính Ulam đã đề nghị từ trước. Với phân phối mũ, cách ấy có nghĩa là lấy $-\ln x$ của một số phân phối đều $x$. Họ cần những con số như thế cho đường đi của các neutron: quãng đường một neutron bay trước khi va phải thứ gì đó có đúng phân phối này. Những vị khách đợi trà của ta là một trường hợp yên bình hơn của cùng công thức ấy.

*Nguồn: Roger Eckhardt, Stan Ulam, John von Neumann, and the Monte Carlo Method, Los Alamos Science, số đặc biệt 1987, trang 131 đến 137, mcnp.lanl.gov.*
