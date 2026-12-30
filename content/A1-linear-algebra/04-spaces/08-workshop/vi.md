---
title: Xưởng thực hành của những thế giới
form: 2
quote: "Mất tích: một cái bánh quy, hàng hai, cột ba, mặt sô-cô-la ngửa. Mười lăm cái còn lại đã khai hết."
by: "Giấy báo trên bàn xưởng"
---

Trên bàn xưởng có dựng một tấm bìa ghi XIN CỨ SỜ VÀO. Oliver cả đời toàn nghe dặn đừng sờ, nên cậu chẳng biết bắt đầu từ đâu.

Ở đây có ba thí nghiệm, sau đó là mười câu đố. Riêng thí nghiệm cuối thì phải đợi trời nắng.

## Phòng thí nghiệm

### Người gác cổng

Chiều nay Oliver nghỉ, và bạn được gác cổng thay cậu. Có bảy hồ sơ xin làm không gian con của mặt phẳng. Bạn có ba câu hỏi của truyện 4.3: có vector $\mathbf 0$ chưa, tổng nào cũng ở trong chứ, bội nào cũng ở trong chứ?

| Hồ sơ | Các thành viên |
|---|---|
| Hai con phố | mọi $(x;y)$ có $x=0$ hoặc $y=0$ |
| Góc phần tư | mọi $(x;y)$ có $x\geq0$ và $y\geq0$ |
| Hình tròn | mọi $(x;y)$ có $x^2+y^2\leq4$ |
| Đường thẳng lệch gốc | mọi $(x;y)$ có $x+y=1$ |
| Các điểm nguyên | mọi $(x;y)$ có $x$ và $y$ là số nguyên |
| Hai núm buộc nhau | mọi $(x;y)$ có $x=y$ |
| Ông vua một mình | chỉ có $(0;0)$ |

::: {.play #stern-clerk}
![Hình 1. Góc phần tư đang đứng ở cổng. Mũi tên u là một thành viên, còn −1 lần u thì không.](figs/01-vi.svg)

**Người gác cổng.** Chọn một hồ sơ, chọn hai thành viên $\mathbf u$ và $\mathbf v$ rồi bấm thử các nút. Sau đó nhận hồ sơ hoặc trả lại. Muốn trả lại, bạn phải tìm ra một kết quả rơi ra ngoài đã. Chơi trên giấy thì cần hai người. Một người vẽ một phần của mặt phẳng lên giấy kẻ ô. Người kia tìm hai thành viên có tổng nằm ngoài, hoặc một thành viên có bội nằm ngoài.
:::

Trước khi thử, hãy đoán xem hồ sơ nào sẽ qua. Có một hồ sơ rất lâu mới lộ chỗ hỏng, và nhìn vào đó thì hiểu vì sao một triệu ví dụ tốt vẫn chưa phải là chứng minh. Kết quả xét cả bảy hồ sơ nằm sau lời giải các câu đố.

### Mười sáu cái bánh quy

Thí nghiệm này cần mười sáu cái bánh quy chỉ phủ sô-cô-la một mặt, và một chút nghị lực. Dùng đồng xu cũng được.

1. Một người xếp chín cái bánh thành hình vuông ba hàng ba cột, mặt sô-cô-la ngửa hay úp tùy thích.
2. Bạn thêm vào mỗi hàng cái bánh thứ tư, sao cho số mặt sô-cô-la ngửa trong hàng là số chẵn. Rồi thêm hàng thứ tư theo cách ấy, lần này xét từng cột.
3. Bạn quay lưng lại. Người kia lật một trong mười sáu cái.
4. Tìm hàng có số mặt sô-cô-la ngửa là lẻ, rồi tìm cột cũng lẻ như thế. Cái bánh bị lật nằm ở chỗ hai đường ấy gặp nhau.

| | Cột 1 | Cột 2 | Cột 3 | Cột 4 | Số mặt sô-cô-la ngửa |
|---|:---:|:---:|:---:|:---:|---|
| Hàng 1 | 1 | 0 | 1 | 0 | chẵn |
| Hàng 2 | 0 | 0 | **0** | 1 | lẻ |
| Hàng 3 | 1 | 1 | 1 | 1 | chẵn |
| Hàng 4 | 0 | 1 | 1 | 0 | chẵn |

Trong bảng, $1$ nghĩa là mặt sô-cô-la ngửa. Chỉ có cột 3 lẻ và chỉ có hàng 2 lẻ, vậy cái bánh bị lật nằm ở hàng 2, cột 3.

![Hình 2. Hàng 2 và cột 3 lẻ. Cái bánh bị lật nằm ở cả hai.](figs/02-vi.svg)

Vì sao lại được? Với $1+1=0$, bàn bánh là một vector của $\mathbb F_2^{\,16}$. Tám yêu cầu kiểu "hàng này chẵn" hay "cột này chẵn" là tám phương trình có vế phải bằng $0$. Vậy những bàn bánh có thể xếp ra ở bước 2 làm thành một không gian con. Lật một cái bánh là bước ra khỏi đó, và những yêu cầu vừa bị phá cho biết bạn đã bước ra ở chỗ nào.

Để ý cái bánh cuối cùng, ở góc hàng 4 cột 4. Ta chọn nó cho vừa cột 4: phía trên có $0$, $1$, $1$, mà $0+1+1=0$. Vậy mà hàng 4 cũng có sẵn $0$, $1$, $1$ và cũng cần đúng một số $0$. Chẳng phải ăn may. Số ở cuối mỗi hàng là tổng của hàng ấy, vẫn với $1+1=0$, nên tính góc này theo cột 4 là cộng đủ chín cái bánh ban đầu, hết hàng này đến hàng khác. Tính theo hàng 4 thì cũng cộng đúng chín cái ấy, hết cột này đến cột khác.

Bây giờ lật hai cái và xem trò này còn lại gì. Nếu chúng nằm cùng một hàng thì có hai cột lẻ mà không hàng nào lẻ. Bạn biết đã có chuyện, nhưng không biết ở hàng nào. Nếu chúng khác hàng mà cũng khác cột thì có hai hàng lẻ và hai cột lẻ, cắt nhau ở bốn chỗ, và có tới hai cặp bánh cùng khớp. Còn nếu lật bốn cái ở bốn góc một hình chữ nhật thì hàng nào, cột nào cũng vẫn chẵn. Bạn đã đi từ một vector của không gian con sang một vector khác cũng ở trong đó, và không ai nhận ra được. Có ai ăn mất một cái thì lại dễ hơn nhiều. Chỗ trống nằm ngay trước mắt, và nếu những cái khác còn nguyên thì cứ nhìn hàng ấy là biết mặt sô-cô-la lúc trước ngửa hay úp.

### Cái bóng quên mất điều gì

Bạn cần một ngày nắng, một tờ giấy đặt trên mặt bàn phẳng, một cây bút chì ngắn và một cây dài. Chấm một điểm trên giấy. Đầu dưới của bút lúc nào cũng đứng ở điểm ấy. Bạn chỉ nhìn tờ giấy thôi, tuyệt đối không nhìn lên mặt trời.

Trước hết, xoay một cây bút thật chậm cho đến khi bóng của nó chỉ còn là một chấm tròn ngay dưới chân. Lúc đó cây bút chỉ thẳng về phía mặt trời. Cây bút thì vẫn dài như thế, mà bóng thì không còn gì. Sau đó đánh một dấu chéo trên giấy. Cầm cây bút ngắn sao cho bóng của đầu bút rơi đúng dấu chéo, rồi làm lại với cây bút dài. Hai cây bút khác nhau, mà hai cái bóng kết thúc ở cùng một chỗ.

![Hình 3. Nhìn từ bên cạnh. Cây bút chỉ về phía mặt trời không có bóng. Cây ngắn và cây dài có cùng một bóng, và từ đầu bút này đến đầu bút kia là một bước theo hướng mặt trời.](figs/03-vi.svg)

Cái bóng là một cỗ máy có ba khe và hai cửa ra. Giả sử mặt trời đứng ở hướng mà cứ lên hai bước thì sang phải một bước, tức là hướng $(1;0;2)$. Khi đó bóng của đầu bút $(x;y;z)$ rơi vào $(x-\tfrac z2;\,y)$. Không gian nghiệm là đường thẳng gồm mọi $t(1;0;2)$, chính là hướng mặt trời, và cây bút đầu tiên của bạn đã tìm ra nó. Hai đầu bút $(3;0;2)$ và $(4;0;4)$ cùng có bóng là $(2;0)$, và hiệu của chúng là $(1;0;2)$.

Đừng dùng đèn bàn thay cho mặt trời. Các tia nắng đến song song với nhau, còn tia sáng của ngọn đèn thì tỏa ra nhiều phía. Giả sử ngọn đèn treo cách điểm ấy $4$ về phía trên. Đầu bút $(1;0;2)$ cao bằng nửa ngọn đèn, và bóng rơi vào $(2;0)$. Đầu bút gấp đôi $(2;0;4)$ đáng lẽ phải có bóng gấp đôi là $(4;0)$. Nhưng đầu bút này cao ngang ngọn đèn, và chẳng có bóng nào trên giấy cả. Vậy cỗ máy này không phải là một ma trận.

## Câu đố

1. Trong ngăn kéo đựng kính lúp, cộng nghĩa là nhân các độ phóng to. Ở đó $-2$ lần kính $3$ là kính nào, và $0$ lần kính $3$ là kính nào?
2. Oliver lại có một cách nhân mới. Lần này cậu để yên số thứ hai: $a\cdot(x;y)=(ax;y)$. Phép cộng vẫn như thường. Điều luật nào trong mười điều bị phạm?
3. Tiếng ngân $f$ trong truyện 4.2 có mỗi lượt sóng dài $8$ phần nghìn giây, và ở nửa sau của lượt sóng, áp suất đối với áp suất ở nửa đầu. Oliver cho loa phát ra âm đối của $f$ để khử tiếng ngân ấy, nhưng muộn mất $4$ phần nghìn giây. Ta nghe thấy gì?
4. Trong thế giới gồm mọi hàm số trên trục số, những phần nào sau đây là không gian con? Các hàm số có $f(0)=0$, có $f(0)=1$, có $f(0)\geq0$, và có $f(0)=f(1)$.
5. Bác William có hai loại gạch $(1;1;1)$ và $(1;0;-1)$. Bác có tới được $(1;2;3)$ không? Có tới được $(1;2;4)$ không?
6. Một cỗ máy nhận $(x;y;z)$ và cho ra $(x+y;\ y+z;\ x+2y+z)$. Máy đánh mất gì? Trong hai đơn hàng $(1;1;1)$ và $(1;1;2)$, máy làm được đơn nào, và với những đầu vào nào?
7. Hai căn phòng của một cỗ máy thường ở hai ngôi nhà khác nhau. Có cỗ máy nào hai khe, hai cửa ra mà không gian cột và không gian nghiệm là cùng một đường thẳng không?
8. (Câu dài nhất.) Hàm số $g$ là hàm chẵn nếu $g(-t)=g(t)$ với mọi $t$, và hàm số $h$ là hàm lẻ nếu $h(-t)=-h(t)$ với mọi $t$. Chứng minh rằng mọi hàm số trên trục số đều là tổng của một hàm chẵn và một hàm lẻ, theo đúng một cách. Với $1+2x+3x^2$ thì hai phần ấy là gì?
9. Đồng hồ có ba giờ mang các số $0$, $1$, $2$, và nó là một trường, viết là $\mathbb F_3$. Trên đồng hồ này, một nửa của $1$ là mấy? Mặt phẳng $\mathbb F_3^{\,2}$ có bao nhiêu vector, và có bao nhiêu đường thẳng qua gốc?
10. Trên $\mathbb F_2$, cả mặt phẳng là hợp của ba đường thẳng qua gốc. Mặt phẳng $\mathbb R^2$ có thể là hợp của ba đường thẳng qua gốc được không?

::: {.answers}
**Lời giải.** 1. Đó là kính đối của kính $3$, dùng hai lần: $3^{-2}=\tfrac19$. Còn $0$ lần kính $3$ là $3^0=1$, tức miếng kính cửa sổ, cũng là vector $\mathbf 0$ của thế giới ấy.

2. Điều 10, và chỉ điều ấy thôi. Theo cách nhân này $2\cdot(3;2)=(6;2)$, nhưng $1\cdot(3;2)+1\cdot(3;2)=(6;4)$.

3. Nghe thấy chính tiếng ngân ấy, mạnh gấp đôi. Sau $4$ phần nghìn giây, tức nửa lượt sóng, $f$ đã thành âm đối của chính mình, nên $f(t-4)=-f(t)$. Âm đối đến muộn là $-f(t-4)$, tức lại là $f(t)$. Cộng cả hai thì được $2f$.

4. Phần thứ nhất và phần cuối. Nếu $f(0)=0$ và $g(0)=0$ thì $f+g$ và $af$ cũng bằng $0$ tại $0$. Hai giá trị tại $0$ và tại $1$ đã bằng nhau thì sau khi cộng hay nhân vẫn bằng nhau. Phần thứ hai thiếu vector $\mathbf 0$. Phần thứ ba chỉ bị cổng thứ ba chặn, vì nếu $f(0)>0$ thì $-f$ có giá trị âm tại $0$.

5. Tới được chỗ thứ nhất: $2\,(1;1;1)-1\,(1;0;-1)=(1;2;3)$. Với $(1;2;4)$, số thứ hai đòi đúng $2$ viên loại một, khi đó số thứ nhất đòi $-1$ viên loại hai, và số cuối cùng thành $3$ chứ không phải $4$.

6. Máy cho ra vector $\mathbf 0$ khi $x=-y$ và $z=-y$, lúc ấy số thứ ba cũng bằng $0$. Vậy máy đánh mất đường thẳng gồm mọi $t(1;-1;1)$. Số thứ ba ở cửa ra luôn là tổng của hai số kia, nên đơn $(1;1;1)$ không làm được. Đơn $(1;1;2)$ thì làm được với $(1;0;1)$, và mọi đầu vào cho đơn này là $(1;0;1)+t(1;-1;1)$.

7. Có, chẳng hạn $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. Máy này nhận $(x;y)$ và cho ra $(y;0)$. Nó xây được trục $x$, và nó đánh mất đúng những vector có $y=0$, tức lại là trục $x$.

8. Lấy $g(t)=\tfrac12\bigl(f(t)+f(-t)\bigr)$ và $h(t)=\tfrac12\bigl(f(t)-f(-t)\bigr)$. Đặt $-t$ vào chỗ của $t$ thì $f(t)$ và $f(-t)$ đổi chỗ cho nhau. Tổng của chúng không đổi, nên $g(-t)=g(t)$. Hiệu thì đổi dấu, nên $h(-t)=-h(t)$. Và $g+h=f$, vì hai nửa của $f(t)$ gộp lại, còn $f(-t)$ triệt tiêu. Các hàm chẵn làm thành một không gian con, các hàm lẻ cũng vậy. Hàm nào vừa chẵn vừa lẻ thì có $f(t)=-f(t)$, nên bằng $0$ ở mọi chỗ, và theo truyện 4.6 thì tổng là trực tiếp. Hai phần là $1+3x^2$ và $2x$.

9. Một nửa của $1$ là $2$, vì $2+2=4$, mà trên đồng hồ này $4$ là $1$. Mặt phẳng có $3\cdot3=9$ vector. Mỗi đường thẳng qua gốc gồm vector $\mathbf 0$ và hai vector nữa. Còn $8$ vector khác $\mathbf 0$ thì chia thành từng đôi như thế, nên có $4$ đường thẳng.

10. Không. Bốn mũi tên $(1;0)$, $(1;1)$, $(1;2)$ và $(1;3)$ có bốn hướng khác nhau, mà ba đường thẳng chỉ chứa được nhiều nhất ba trong số ấy. Lập luận này đúng với mọi số hữu hạn đường thẳng. Sang $\mathbb F_2$ thì hỏng, vì ở đó chỉ có vỏn vẹn ba mũi tên khác $\mathbf 0$.

**Bảy hồ sơ.** Có hai hồ sơ được nhận. Với hai núm buộc nhau, $(r;r)+(s;s)=(r+s;\,r+s)$ và $a(r;r)=(ar;ar)$, còn với ông vua một mình thì kết quả nào cũng là $(0;0)$. Mỗi hồ sơ khác bị trả lại vì một kết quả rơi ra ngoài.

| Hồ sơ | Một kết quả rơi ra ngoài |
|---|---|
| Hai con phố | $(2;0)+(0;3)=(2;3)$ |
| Góc phần tư | $-1\cdot(3;2)=(-3;-2)$ |
| Hình tròn | $2\cdot(2;0)=(4;0)$ |
| Đường thẳng lệch gốc | $0\cdot(2;-1)=(0;0)$ |
| Các điểm nguyên | $\tfrac12\cdot(3;1)=(\tfrac32;\tfrac12)$ |

Hồ sơ rất lâu mới lộ chỗ hỏng là các điểm nguyên. Ở đó có vector $\mathbf 0$, có mọi tổng và mọi bội nguyên.
:::

## Sổ tay của cả chương

| Ý tưởng | Hình ảnh để nhớ | Câu hỏi được trả lời |
|---|---|---|
| Không gian vector | Bản hiến pháp trên cửa thư viện | Phải làm được những gì thì mới là vector? |
| Hàm số là vector | Khe hở trên tờ giấy | Cộng hai bài hát thế nào? |
| Không gian con | Ba cái cổng và con dấu | Một phần của thế giới có tự làm thành thế giới không? |
| Không gian sinh | Lối gạch ra giếng | Mấy vị khách này vào thì ai phải vào theo? |
| Không gian cột | Sổ đặt hàng của ông Edmund | Đơn này có làm được không? |
| Không gian nghiệm | Con mèo trên lưng con gà chỉ gió | Những đầu vào nào cho ra cùng một kết quả? |
| Tổng và tổng trực tiếp | Một lá thư, một địa chỉ | Có tách được không, và có đúng một cách không? |
| Trường | Công tắc bấm hai lần | Được dùng những số nào để nhân với vector? |

::: {.verse}
**Alice kể cho mèo nghe**

| Mèo ơi, tớ mới đi xa,
| Ghé vương quốc nọ, cả nhà một ông.
| Hát thêm bài đối, thành không.
| Hai viên gạch trải khắp đồng dưới chân.
| Đèn kia ai bấm hai lần,
| Vừa lên đã tắt, tần ngần tối thui.
| Qua ba cổng hẹp, tớ chui.
| Lá thư hai lối cứ lùi lũi sang.
| Lạ thay, suốt cả dọc đàng,
| Chẳng ai hỏi vector rằng: dài không?
:::

## Cánh cửa tiếp theo

Trong đống đồ Alice dốc từ túi ra có ba mũi tên bằng bìa cứng, $(2;1)$, $(1;2)$ và $(3;3)$. Cô đặt cả ba lên giấy kẻ ô rồi bỏ đi một cái. Hai cái còn lại vẫn tới được khắp mặt phẳng. Cô đặt cái ấy về chỗ cũ, bỏ cái khác, và cũng thế. Bỏ cái thứ ba, vẫn thế. Nhưng khi cô bỏ đi hai cái, mũi tên còn lại chỉ có mỗi đường thẳng của mình.

![Hình 4. Hai mũi tên nào trong ba cái cũng dệt được một tấm lưới phủ kín mặt phẳng. Một mũi tên đứng riêng thì chỉ có một đường thẳng.](figs/04-vi.svg)

Vậy là thừa ra một mũi tên, mà chẳng chỉ được vào cái nào để bảo là cái thừa. Alice muốn biết làm sao mới nhìn mấy mũi tên đã thấy là có thừa, khỏi phải thử từng cái. Oliver thì muốn biết chuyện khác. Nếu hai bạn mỗi người tự chọn lấy các mũi tên của mình, không lấy thừa cái nào, thì rốt cuộc số mũi tên của hai bên có luôn bằng nhau không?
