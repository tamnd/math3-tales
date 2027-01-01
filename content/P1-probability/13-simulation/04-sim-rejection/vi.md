---
title: Bỏ đi những gì không khít
form: 2
quote: "Chín giờ hai mươi mốt, túi nước nóng được mang đến. Tôi không hề gọi, nhưng phải thú thật là lúc ấy tôi đang lạnh."
by: "Trích sổ góp ý của khách sạn ông Bodmur"
---

Trong bếp của khách sạn có một ngăn kéo thấp, dùng để cất mấy con dao thái thịt cỡ lớn. Cô bé Alice cho dao đi ngủ trên một chiếc khăn, lót giấy trắng vào ngăn kéo trống rồi vẽ lên đó đường cong của các túi nước nóng. Mép trước của ngăn kéo là một giờ đồng hồ: chín giờ ở đầu bên trái, mười giờ ở đầu bên phải.

Đường cong ấy lấy từ sổ ghi chép qua nhiều mùa đông của ông Bodmur. Ở phần $x$ của giờ đồng hồ, đường cong có độ cao

$$ f(x)=20x(1-x)^3 . $$

Lúc chín giờ và lúc mười giờ, độ cao là $0$. Chín giờ mười lăm ứng với $x=\frac14$, và ở đó độ cao là $20\cdot\frac14\cdot\frac{27}{64}=2{,}109$. Độ dốc của đường cong là $20(1-x)^2(1-4x)$. Trước $x=\frac14$ độ dốc dương, sau đó thì âm, vậy đỉnh nằm ở đấy. Độ cao này không phải là xác suất, vì nó lớn hơn $1$. Xác suất là diện tích phía dưới đường cong, và toàn bộ diện tích ấy bằng $1$.

| Trong 1000 túi | 9:00 đến 9:15 | 9:15 đến 9:30 | 9:30 đến 9:45 | 9:45 đến 10:00 |
|---|---:|---:|---:|---:|
| số túi được gọi | 367 | 445 | 172 | 16 |

![Hình 1. Đường cong của các túi nước nóng. Bốn phần diện tích là tỉ lệ của bốn khoảng mười lăm phút.](figs/01-vi.svg)

Muốn đọc ngược thì trước hết phải có đường cong cộng dồn các diện tích kể từ chín giờ, mà công thức ấy lại có cả $x^5$. Họ không thấy cách nào giải ra $x$. Alice bảo: "Thế thì mình không giải nữa", rồi cô xin một bát đậu khô.

## Đậu trong ngăn kéo

Vách sau của ngăn kéo vừa chạm đỉnh đường cong, tức là cách mép trước $2{,}109$. Mỗi hạt đậu nhận từ cái máy hai số công bằng. Số thứ nhất cho biết hạt đậu nằm cách mép trái bao xa. Số thứ hai nhân với $2{,}109$ thì cho biết hạt đậu cách mép trước bao xa. Họ gọi khoảng cách này là độ cao của hạt đậu, vì độ cao của đường cong cũng đo theo chiều ấy, từ mép trước vào đến vách sau. Nhờ vậy, trong ngăn kéo không có chỗ nào được ưu ái hơn chỗ nào. Điều đó đúng nếu hai con số đều công bằng và độc lập với nhau, và cũng như mọi tối, họ giả sử là thế.

Sau đó chỉ còn một quy tắc. Hạt nào nằm dưới đường cong, tức là giữa mép trước và đường cong, thì được ở lại, và vị trí của hạt ấy dọc theo mép trước là giờ mang một túi nước nóng. Hạt nào nằm phía sau đường cong thì phải ra khỏi ngăn kéo.

| Hạt đậu | Số thứ nhất | Độ cao của hạt đậu | Độ cao của đường cong ở đó | Kết quả |
|---|---:|---:|---:|---|
| 1 | 0,0164 | 0,484 | 0,313 | bỏ |
| 2 | 0,7712 | 0,349 | 0,185 | bỏ |
| 3 | 0,8112 | 1,718 | 0,109 | bỏ |
| 4 | 0,7937 | 1,299 | 0,139 | bỏ |
| 5 | 0,5225 | 1,804 | 1,138 | bỏ |
| 6 | 0,3544 | 1,633 | 1,907 | ở lại: 9:21 |

![Hình 2. Chín hạt đậu đầu tiên trong ngăn kéo. Các hạt 6, 8 và 9 nằm dưới đường cong.](figs/02-vi.svg)

Năm hạt đã bị bỏ ra mà chưa túi nước nóng nào có giờ. Ông Bodmur nhìn năm hạt đậu trong bát, rồi nhìn Alice. Đến hạt thứ sáu thì được. Hạt ấy ứng với $60\cdot0{,}3544=21{,}3$ phút sau chín giờ. Hết $39$ hạt thì họ có đủ hai mươi thời điểm, sớm nhất là chín giờ ba phút, muộn nhất là mười giờ kém tám.

## Vì sao đường cong hiện ra

Nhặt bỏ đậu cho đến khi vừa ý, làm thế có được phép không? Alice chọn trong ngăn kéo ba dải hẹp rộng bằng nhau, và hỏi số phận của những hạt đậu rơi vào đó ra sao.

| Dải | Độ cao của đường cong | Cứ 27 hạt rơi vào dải thì ở lại |
|---|---:|---:|
| lúc 9:15 | 2,109 | 27 |
| lúc 9:30 | 1,25 | 16 |
| lúc 9:45 | 0,234 | 3 |

Các dải rộng như nhau nên trung bình nhận được số đậu như nhau. Lúc chín giờ mười lăm, đường cong lên tới tận vách sau, nên hạt nào cũng được ở lại. Lúc chín rưỡi, đường cong chỉ che $\frac{1{,}25}{2{,}109}=\frac{16}{27}$ của dải. Số đậu ở lại trong ba dải có tỉ lệ $27:16:3$, và độ cao của đường cong ở ba chỗ ấy cũng có đúng tỉ lệ này.

![Hình 3. Ba dải rộng bằng nhau. Trong mỗi dải, phần đậu ở lại bằng độ cao của đường cong chia cho độ cao của vách.](figs/03-vi.svg)

Dải nào cũng vậy, và nhiều dải đặt cạnh nhau cũng vậy. Những hạt ở lại trải đều trên phần diện tích dưới đường cong. Có bao nhiêu hạt nằm trong một khoảng mười lăm phút thì chỉ do diện tích ở đó quyết định, mà diện tích ấy chính là xác suất ta muốn có. Bây giờ nếu quên đi hạt đậu cách mép trước bao xa, chỉ giữ lại vị trí của hạt dọc theo mép, thì ta được một thời điểm tuân theo đường cong. Những hạt bị bỏ cũng có phần việc của mình: nhờ chúng mà mười giờ kém mười lăm hiếm đúng như phải hiếm.

::: {.verse}
**Ngăn kéo đậu**

| Hạt nằm ngoài nét vẽ
| Trả lại bát, là xong.
| Đừng đẩy về mép trước
| Kẻo mất dáng đường cong.
|
| Hạt nằm dưới thì giữ,
| Đọc thành phút, thành giờ.
| Hai số mới, gieo tiếp,
| Hai mươi khách đang chờ.
:::

## Hai cách làm hỏng

Oliver tiếc mấy hạt đậu trong bát. Theo cậu, hạt nào nằm quá xa thì cứ đẩy về phía mép trước cho đến khi lọt xuống dưới đường cong. Vị trí dọc theo mép trước vẫn như cũ, mà chẳng mất hạt nào. Họ thử cả hai cách với cùng $600$ hạt đậu.

| Vẫn 600 hạt đậu ấy | Khoảng 1 | Khoảng 2 | Khoảng 3 | Khoảng 4 |
|---|---:|---:|---:|---:|
| dự kiến theo đường cong, trên 296, đã làm tròn | 109 | 132 | 51 | 5 |
| Alice, 296 hạt ở lại | 107 | 140 | 45 | 4 |
| Oliver, đẩy cả 600 hạt về phía trước | 161 | 166 | 142 | 131 |

Mỗi số đếm của Alice đều lệch chưa đến một độ lệch chuẩn; các độ lệch chuẩn này là chừng $8$, $9$, $6$ và $2$ hạt. Còn ở hàng của Oliver, bốn khoảng gần như bằng nhau. Không thể khác được, vì hạt nào cũng ở lại thì có ai hỏi đến đường cong nữa đâu. Chỉ còn số thứ nhất quyết định, mà số ấy trải đều trên cả giờ đồng hồ. Vậy hạt đậu nào bị bỏ thì phải mang theo cả số thứ nhất của mình, và hạt sau được nhận hai số mới.

![Hình 4. 600 hạt đậu của buổi tối. 296 hạt màu xanh nằm dưới đường cong.](figs/04-vi.svg)

![Hình 5. Số đậu ở lại trong từng khoảng mười lăm phút, và cũng số đếm ấy khi mọi hạt đều bị đẩy về phía mép trước. Vạch cam là số mà đường cong đòi hỏi; ở bên phải, với 600 hạt, là 220; 267; 103 và 9.](figs/05-vi.svg)

Lỗi thứ hai khó thấy hơn. Ngăn kéo đựng khăn ăn thì tiện tay hơn, nhưng vách sau của ngăn này chỉ ở độ cao $1{,}5$, nên một mẩu đường cong không nằm lọt. Nhìn đậu thì không biết được, mà số hạt ở lại còn nhiều hơn trước. Nhưng giữa hai điểm nơi đường cong vượt ra ngoài ngăn kéo, dải nào cũng giữ lại mọi hạt đậu, dù đường cong ở đó cao quá một chút hay cao quá nhiều. Trong $1000$ túi, bốn khoảng sẽ nhận chừng $355$, $427$, $199$ và $18$ túi. Lúc đông khách nhất sau chín giờ đã bị san bớt.

![Hình 6. Ngăn kéo đựng khăn ăn cắt mất đỉnh của đường cong. Các túi nước nóng khi ấy tuân theo hình thấp hơn.](figs/06-vi.svg)

Vì thế phải kiểm tra vách trước lần gieo đầu tiên: chỗ nào vách cũng phải cao ít nhất bằng đường cong. Vách cao quá thì các thời điểm vẫn đúng, chỉ có điều nhiều hạt đậu phải quay về bát hơn.

## Mỗi túi tốn mấy hạt đậu

Ngăn kéo rộng $1$ và cao $2{,}109$, nên có diện tích $2{,}109$. Diện tích dưới đường cong là $1$. Vậy một hạt đậu ở lại với xác suất $\frac{1}{2{,}109}=0{,}474$. Về thời gian chờ thành công đầu tiên, Chương 5 đã cho một quy tắc: nếu mỗi lần thử thành công với xác suất $p$ thì trung bình cần $\frac1p$ lần thử. Ở đây là $2{,}11$ hạt cho một túi, và chừng $42$ hạt cho hai mươi túi. Họ đã dùng $39$ hạt.

Như vậy, chi phí trung bình bằng diện tích ngăn kéo chia cho diện tích dưới đường cong. Số hạt phải gieo chẳng cho biết gì về thời điểm sẽ nhận được, vì mỗi hạt mới đều có cơ hội y như hạt đầu tiên.

Cuối buổi, ông Bodmur thú nhận rằng ông không sao nhớ nổi số $20$ trong công thức. Alice chỉ cho ông thấy là quên cũng được. Bỏ số ấy đi thì đường cong thấp xuống hai mươi lần, và đỉnh chỉ còn $\frac{27}{256}=0{,}105$. Vách cũng hạ thấp hai mươi lần. Mỗi hạt đậu vẫn có số thứ hai như trước, nên hạt ấy nằm dưới đường cong mới khi và chỉ khi đã nằm dưới đường cong cũ. Số $20$ chỉ có mặt để diện tích bằng $1$. Với những hạt đậu thì hình dáng là đủ.

## Con đường đã đi

![Hình 7. Từ đường cong trong ngăn kéo đến hai mươi túi nước nóng.](figs/07-vi.svg)

Hai mươi thời điểm đã nằm trên giấy, và ông Bodmur mang ra một tờ khác. Suốt nhiều năm, ông đã đo xem khi khay trà được đưa tới nơi, mỗi tách trà nằm lệch khỏi tâm đĩa lót bao nhiêu. Các độ lệch ấy tuân theo ngọn đồi của Chương 6, thoải mãi về hai phía không bao giờ dứt. Chẳng ngăn kéo nào đủ rộng cho ngọn đồi ấy, và diện tích của nó cũng không có công thức. Oliver đề nghị chỉ xét khoảng cách thôi, rồi xoay cái tách sau. Lẽ nào hai ngọn đồi cùng một lúc lại dễ hơn một ngọn?

## Bí mật toán học

Đường cong $f(x)\ge0$ nằm phía trên đoạn từ $0$ đến $1$. Diện tích dưới đường cong là $A$. Chỗ nào vách $M$ cũng cao ít nhất bằng đường cong.

> **Một hạt đậu:** lấy hai số công bằng độc lập $u$ và $v$. Hạt đậu nằm tại $x=u$, ở độ cao $v\,M$.
>
> **Quy tắc:** giữ $x$ nếu hạt đậu nằm dưới đường cong,
>
> $$ v\,M<f(x). $$
>
> Nếu không, bỏ cả hai số và bắt đầu lại với hai số mới.
>
> **Kết quả:** số $x$ được giữ rơi vào mỗi khoảng với xác suất bằng (diện tích trên khoảng ấy) chia cho $A$.
>
> **Chi phí:** trung bình $\frac{M}{A}$ hạt đậu cho một giá trị.

Hãy đọc $v\,M<f(x)$ là "hạt đậu cách mép trước một đoạn nhỏ hơn độ cao của đường cong tại chính chỗ ấy". Với các túi nước nóng, $A=1$ và $M=\frac{135}{64}$. Trong sách, cách làm này gọi là *phương pháp loại bỏ* (rejection sampling), cũng gọi là chấp nhận và bác bỏ. Vách không nhất thiết phải phẳng. Đường cong $g$ nào mà ta đã biết cách lấy số cũng dùng được, miễn là kéo nó lên thành $c\,g$ sao cho chỗ nào cũng cao ít nhất bằng $f$. Ta lấy $x$ theo $g$ rồi giữ lại với xác suất $\frac{f(x)}{c\,g(x)}$; lý do vẫn là so sánh từng dải.

Khi phải lấy nhiều số cùng một lúc thì phần bị bỏ lớn dần. Hãy lấy hai số từ $-1$ đến $1$ và chỉ giữ lại khi tổng các bình phương không quá $1$. Trong $1000$ lần thử có chừng $785$ lần được giữ, vì đó là một hình tròn trong một hình vuông. Với ba số thì còn $524$ lần. Với mười số thì trong $1000$ lần chỉ còn hai ba lần; con số này ở đây ta đành tin. Những trường hợp như thế cần một ý tưởng mới, và ba tối nữa ta sẽ gặp.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trải đều dưới đường cong | Đậu trong ngăn kéo | Lấy số theo một phân phối mà không cần đọc ngược |
| Hai số mới | Hạt đậu mang theo cả vị trí | Giữ cho giờ hiếm vẫn hiếm |
| Vách cao hơn đường cong | Ngăn kéo đựng khăn ăn | Kiểm tra trước lần gieo đầu tiên |
| Diện tích chia diện tích | 2,11 hạt đậu cho một túi | Biết trước chi phí |
| Chỉ cần hình dáng | Số 20 bị quên | Làm được cả khi không biết tổng diện tích |

## Thử nghĩ xem

1. Ở một khách sạn khác, đường cong của các túi nước nóng là $f(x)=2x$. Vách phải cao ít nhất bao nhiêu? Hạt đậu có hai số $u=0{,}6$ và $v=0{,}45$ có được ở lại không? Trung bình một túi tốn mấy hạt đậu?
2. Cái máy nhỏ chia ghế chỉ các số từ $0$ đến $7$ với xác suất bằng nhau. Làm sao biến nó thành một con xúc xắc sáu mặt công bằng? Trung bình mỗi lần gieo phải quay máy mấy vòng?
3. Khi hạt đậu nằm quá xa, bây giờ Oliver giữ lại số thứ nhất và chỉ lấy lại số thứ hai, cho đến khi hạt đậu lọt xuống dưới đường cong. Các thời điểm của cậu tuân theo phân phối nào?

::: {.answers}
**Lời giải.** 1. Độ cao lớn nhất là $2$, tại $x=1$, nên vách phải ở độ cao $2$ trở lên. Với vách ở $2$, hạt đậu có độ cao $0{,}9$, còn đường cong ở đó cao $1{,}2$: hạt được ở lại. Ngăn kéo có diện tích $2$, dưới đường cong có diện tích $1$, nên trung bình mỗi túi tốn hai hạt đậu. 2. Giữ các số từ $0$ đến $5$, bỏ số $6$ và số $7$. Sáu số được giữ có xác suất bằng nhau. Mỗi vòng quay dùng được với xác suất $\frac68$, nên trung bình cần $\frac86=\frac43$ vòng. 3. Số thứ nhất nào rồi cũng được giữ, dù cậu phải thử bao nhiêu lần đi nữa. Vậy các thời điểm trải đều trên cả giờ đồng hồ, như thể không hề có đường cong.
:::

## Ghi chú lịch sử

**Một lá thư về hai cách làm.** Năm 1947, John von Neumann viết thư cho Stanislaw Ulam về những cách biến các số ngẫu nhiên trải đều thành các số tuân theo phân phối khác. Cách thứ nhất là đề xuất của chính Ulam: đọc ngược đường cong cộng dồn các diện tích. Cách thứ hai dành cho những trường hợp khó làm như vậy. Người ta lấy hai dãy số độc lập và chấp nhận một giá trị của dãy thứ nhất nếu giá trị của dãy thứ hai nằm dưới đường cong. Các số ấy cần cho những phép tính về neutron ở Los Alamos, thuộc công việc chế tạo vũ khí hạt nhân.

*Nguồn: Roger Eckhardt, Stan Ulam, John von Neumann, and the Monte Carlo Method, Los Alamos Science, số đặc biệt 1987, trang 131 đến 137, mcnp.lanl.gov.*

**Một đồng xu không công bằng.** Trong một bài giảng in năm 1951, von Neumann chỉ cách loại bỏ để chữa một đồng xu bị lệch. Ta tung đồng xu hai lần. Nếu được hai mặt ngửa hoặc hai mặt sấp thì bỏ cả hai lần tung và thử lại. Ngửa rồi sấp thì tính là ngửa, sấp rồi ngửa thì tính là sấp. Nếu các lần tung độc lập, hai kết quả ấy có xác suất bằng nhau, cho dù đồng xu lệch nặng đến đâu. Ông viết rằng quá trình này "hoàn toàn không thiên lệch", tuy nhiều nhất chỉ đạt 25 phần trăm hiệu suất của cách tung thông thường.

*Nguồn: John von Neumann, Various Techniques Used in Connection with Random Digits, National Bureau of Standards, Applied Mathematics Series 12, 1951, trang 36 đến 38, mcnp.lanl.gov.*
