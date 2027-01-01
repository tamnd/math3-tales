---
title: Thứ lọt qua cửa lò
form: 2
quote: "Tôi cho viên nhỏ vào trước, xếp theo độ bóng. Mặt số đáp: ba. Ai hỏi nó cũng đáp vậy."
by: "Oliver ghi trong sổ than, thứ tư"
---

Oliver đã trộn mẻ than thứ hai bằng một chiếc thìa cà phê, thế mà cái lò hơi chẳng nói được một lời cảm ơn.

Hôm ấy là thứ tư. Trong gian lò hơi, bà Gessolk đốt lò có hai đống than, một đống than cứng và một đống than mềm. Mỗi mẻ là bao nhiêu xẻng thứ này, bao nhiêu xẻng thứ kia. Than đi qua cửa lò, cửa sập lại, và phía sau có một mặt số hiện ra một con số. Bà xúc vào ba xẻng than cứng, không có than mềm, kim dừng ở số 3. Oliver tin mình làm khéo hơn. Cậu lấy hai xẻng than cứng, một xẻng than mềm, dùng thìa gạt phẳng từng xẻng rồi mới đổ vào. Kim dừng ở số 3. Tới lượt cô bé Alice, cô hất vào ba xẻng than mềm mà chẳng buồn nhìn, và kim lại dừng ở số 3.

![Hình 1. Ba mẻ than trước cửa lò. Ô vuông sẫm là một xẻng than cứng, hình tròn nhạt là một xẻng than mềm.](figs/01-vi.svg)

Cỗ máy sau cửa lò biết gì về một mẻ than, và nó đã quên mất những gì?

## Thay đổi mà mặt số không hay

Ta viết một mẻ than thành cặp số $(x,y)$, với $x$ xẻng than cứng và $y$ xẻng than mềm. Số âm nghĩa là xúc bớt ra. Tất cả các mẻ làm thành mặt phẳng $V=\mathbb R^2$. Mặt số là một ánh xạ, ta gọi là $T$, và Alice mau chóng tìm ra quy tắc của nó:

$$T(x,y)=x+y$$

| Ai xúc | Cứng $x$ | Mềm $y$ | Mặt số $x+y$ |
|---|---:|---:|---:|
| Bà Gessolk | 3 | 0 | 3 |
| Oliver | 2 | 1 | 3 |
| Alice | 0 | 3 | 3 |

Muốn đi từ mẻ của bà Gessolk sang mẻ của Oliver thì bớt một xẻng cứng và thêm một xẻng mềm. Đó là bước $(-1,1)$, và kim không nhúc nhích, vì $-1+1=0$. Những bước kiểu này là các mẻ $(a,b)$ có $a+b=0$, tức $b=-a$. Chúng là các bội của $(1,-1)$. Gộp lại, chúng làm thành **hạt nhân** của $T$, tập hợp tất cả những gì $T$ đưa về $0$, và ta viết $K=\ker T$.

Khi nào hai mẻ $u$ và $v$ cho cùng một số? $T(u)=T(v)$ nghĩa là $T(u)-T(v)=0$, mà $T$ tuyến tính nên đó là $T(u-v)=0$. Vậy hiệu của hai mẻ thuộc $K$, và hai mẻ nằm trong cùng một lớp kề của $K$. Nhắc lại chuyện hôm thứ hai: lớp kề là một mẻ cùng với mọi mẻ có được khi cộng thêm một phần tử của hạt nhân.

![Hình 2. Mặt phẳng của mọi mẻ than. Ba mẻ cho số 3 nằm trên một đường thẳng, và mỗi đường thẳng là một lớp kề của hạt nhân. Đường đậm chính là hạt nhân.](figs/02-vi.svg)

Mặt phẳng được kẻ bằng các đường $x+y=c$. Mặt số phân biệt được đường này với đường kia, ngoài ra không phân biệt được gì hơn. Oliver ngắm hình vẽ một lúc rồi đem cất chiếc thìa.

## Mặt số dành cho đường thẳng

Mọi mẻ trên cùng một đường đều cho cùng một số. Vậy ta có thể treo luôn con số ấy lên đường thẳng. Làm thế ta được một ánh xạ mới, viết thêm một gạch ngang trên đầu, tác động lên các lớp kề:

$$\bar T(v+K)=T(v)$$

Chữ $v$ ở vế phải là một mẻ trên đường ấy, do ai đó chọn. Hôm thứ ba, gặp quy tắc nào kiểu này ta cũng hỏi: chọn mẻ khác thì kết quả có đổi không? Lần này thì không. Mẻ khác trên cùng một đường là $v+k$ với $k$ thuộc $K$, và $T(v+k)=T(v)+T(k)=T(v)+0$.

Như vậy cỗ máy gồm hai khâu. Khâu đầu là ánh xạ thương $q$. Nó đưa mẻ than tới đường thẳng của mẻ ấy và quên hết mọi thứ thuộc $K$. Khâu sau là $\bar T$. Nó đưa đường thẳng tới con số của đường ấy.

![Hình 3. Cỗ máy làm việc qua hai khâu. Trước hết q đưa mẻ than tới đường thẳng, sau đó đường thẳng nhận con số của mình. Dấu ↦ đọc là "đi tới".](figs/03-vi.svg)

Khâu sau có làm mất gì không? Giả sử $\bar T$ cho số $0$ ở đường thẳng của $v$. Khi đó $T(v)=0$, nên $v$ thuộc hạt nhân, và đường thẳng của $v$ là $K$, tức vector 0 của không gian thương. Một ánh xạ tuyến tính chỉ đưa riêng vector 0 về $0$ thì không bao giờ nhập hai thứ khác nhau làm một. Vậy $\bar T$ không làm mất gì. Nó cũng tuyến tính, vì $T$ tuyến tính và muốn cộng hai đường thì ta cộng hai mẻ của chúng. Thêm nữa, mỗi số mà mặt số có thể hiện ra đều thuộc về một đường nào đó. Tập hợp các số ấy là **ảnh** của $T$.

Ánh xạ tuyến tính không làm mất gì và đạt tới tất cả thì là một đẳng cấu. Chương 6 của cuốn sách đầu tiên gọi đó là một lần đổi tên. Vậy ta đã tìm ra điều này:

$$V/\ker T\cong\operatorname{im}T$$

Dấu $\cong$ nói rằng có một phép đổi tên như thế. Câu này là **định lý đẳng cấu thứ nhất**, và nó đúng cho mọi ánh xạ tuyến tính giữa hai không gian bất kỳ.

::: {.verse}
**Mặt số**

| Rút ra một xẻng than mềm,
| Lấy than cứng đổ bù thêm vào lò.
| Cái kim đứng lặng, là do
| Nó đong tổng số, không dò loại than.
:::

## Mặt số nào đọc được một đường thẳng?

Trên vách lò còn hai mặt số nữa. Một cái chỉ sức nóng, bằng $2x+2y$. Cái kia chỉ đếm than cứng và hiện số $x$. Giả sử có người chỉ cho bạn biết đường thẳng, "những mẻ có $x+y=3$", không nói gì thêm. Bạn đoán trước được mặt số nào?

| Mẻ trên đường ấy | Sức nóng $2x+2y$ | Than cứng $x$ |
|---|---:|---:|
| $(3,0)$ | 6 | 3 |
| $(2,1)$ | 6 | 2 |
| $(0,3)$ | 6 | 0 |
| Bước $(1,-1)$ | 0 | 1 |

Sức nóng thì đọc được từ đường thẳng. Than cứng thì không, vì trên cùng một đường nó có nhiều giá trị khác nhau. Hàng cuối cho biết lý do. Bước $(1,-1)$ không làm sức nóng thay đổi, nhưng làm lượng than cứng tăng $1$.

Phép thử chung là thế này. Cho $W$ là không gian con của $V$. Một ánh xạ tuyến tính $S$ trên $V$ cho ta một ánh xạ trên $V/W$ khi và chỉ khi $S$ đưa mọi vector của $W$ về vector 0. Nếu có một $w$ thuộc $W$ mà $S(w)$ khác $0$, thì $0$ và $w$ nằm chung một lớp kề mà giá trị lại khác nhau. Nếu $S$ qua được phép thử thì trên $V/W$ có đúng một ánh xạ như thế, vì đường nào cũng có một mẻ, và mẻ ấy quyết định luôn giá trị. Người ta nói $S$ **phân tích qua** $V/W$.

$W$ không nhất thiết phải là cả hạt nhân. Lấy ba loại than và mặt số $x+y+z$, và chỉ hẹn nhau bỏ qua các bước dọc theo $(1,-1,0)$. Mặt số vẫn đọc được từ các lớp kề này. Nhưng ánh xạ trên các lớp kề vẫn đưa lớp kề của $(0,1,-1)$ về $0$, mà lớp kề ấy không phải là vector 0. Thành ra khâu sau còn phải quên nốt một phần. Chỉ khi $W$ là cả hạt nhân thì khâu sau mới không làm mất gì.

## Lại nói về số chiều

Hôm thứ ba ta đã thấy: số chiều của $V/W$ bằng số chiều của $V$ trừ đi số chiều của $W$. Lấy $W=\ker T$ rồi dùng định lý vừa rồi, với không gian $V$ có số chiều hữu hạn ta được:

$$\dim V-\dim\ker T=\dim\operatorname{im}T$$

Với mấy mẻ than thì đó là $2-1=1$. Bạn đã biết định luật này từ cuốn sách đầu tiên, nơi người ta đếm cột có phần tử trụ và cột không có phần tử trụ. Bây giờ nó có thêm một lý do khác: ảnh là bản sao của $V/\ker T$.

Vậy $V/K$ có phải là một phần của mặt phẳng không? Oliver bảo cậu biết nó nằm ở đâu. Mỗi đường thẳng gặp trục than cứng đúng một lần, tại $(c,0)$, nên trên trục ấy mỗi đường có đúng một điểm. Điều này đúng, và trục ấy là một bản sao của $V/K$. Nhưng Alice tìm ra những điểm $(0,c)$ trên trục than mềm, và chúng cũng làm được việc y như thế.

![Hình 4. Hai bản sao của không gian thương. Mỗi đường thẳng có một điểm trên trục này và một điểm trên trục kia. Mặt số không ưu tiên trục nào.](figs/04-vi.svg)

Một không gian con gặp mỗi lớp kề đúng một lần gọi là một không gian con bù của $K$. Có nhiều không gian con bù, và ta phải chọn một. Không gian thương thì không cần chọn gì, và phần tử của nó là cả đường thẳng chứ chẳng phải một mẻ than.

## Bảy ngọn đèn trong hơi nước

Quên đi có khi nào lại có lợi? Trong gian lò có một hàng bảy ngọn đèn, để người ở chỗ thang máy đánh tín hiệu xuống. Đèn sáng là $1$, đèn tắt là $0$, và ta tính như trên đồng hồ hai giờ, nghĩa là $1+1=0$. Hơi nước dày, nên thỉnh thoảng có một trong bảy ngọn bị nhìn nhầm. Có tìm ra được đó là ngọn nào không?

Ta đánh số đèn từ 1 đến 7 và viết mỗi số bằng ba chữ số $0$ và $1$: hàng bốn, hàng hai, hàng đơn vị. Chẳng hạn $5=4+1$ viết là $101$.

| Đèn | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Ba chữ số | 001 | 010 | 011 | 100 | 101 | 110 | 111 |

Cỗ máy $S$ cộng ba chữ số của mọi ngọn đèn đang sáng, cộng riêng từng cột, với $1+1=0$ và không nhớ sang cột khác. Người ở chỗ thang máy đã hẹn chỉ gửi những tín hiệu có $S=000$, chẳng hạn $1110000$, vì $001+010+011=000$. Vậy các tín hiệu là hạt nhân của $S$.

Bây giờ đèn 5 bị nhìn nhầm, và bà Gessolk thấy $1110100$. Bà cộng $001+010+011+101$ được $101$, và đó là số năm. Tổng ấy chính là số của ngọn đèn bị nhìn nhầm.

![Hình 5. Tín hiệu gửi đi và tín hiệu nhìn thấy. Chữ số của các đèn sáng cộng lại thành 101, chính là số của ngọn đèn bị nhầm.](figs/05-vi.svg)

Lý do là $S$ tuyến tính. Cái bà nhìn thấy là tín hiệu cộng với chỗ nhầm. Vậy $S$ của cái nhìn thấy là $S(\text{tín hiệu})+S(\text{nhầm})$, và phần đầu là $000$. Cỗ máy quên hết tín hiệu, chỉ giữ lại số của ngọn đèn.

Định lý của chúng ta đếm được các trường hợp. Chỉ với đèn 1, 2 và 4 đã tạo được đủ $8$ tổng từ $000$ đến $111$. Vậy $S$ có $8$ giá trị, và các tín hiệu có $8$ lớp kề: một lớp cho "không nhầm" và mỗi ngọn đèn một lớp. Có $2^7=128$ cách bật tắt bảy ngọn đèn, mà các lớp kề đông như nhau, nên mỗi lớp có $128/8=16$ phần tử. Nói riêng, có $16$ tín hiệu.

Nếu nhầm hai ngọn thì cỗ máy vẫn báo một ngọn, nhưng đó chẳng phải ngọn nào trong hai ngọn bị nhầm. Quy tắc cần lời bảo đảm rằng có nhiều nhất một chỗ nhầm.

## Con đường đã đi

![Hình 6. Từ ba mẻ than đến hình dạng của mọi cỗ máy tuyến tính.](figs/06-vi.svg)

Đến tối, hơi nước làm mọi thứ ẩm sũng. Bà Gessolk tháo tấm màn dày treo trước ấm nước lớn, tấm màn che hết các ống phía sau, để đem đi giặt. Trong lúc chờ khô, bà bảo, đành dùng tạm hai tấm màn mỏng.

Trước đây ta quên một lượt là xong. Nay chia ra quên hai lượt thì có được không?

## Bí mật toán học

> **Ánh xạ đi ra từ không gian thương.** Cho $W$ là không gian con của $V$ và $T:V\to U$ là ánh xạ tuyến tính có $T(w)=0$ với mọi $w\in W$. Khi đó có đúng một ánh xạ tuyến tính $\bar T:V/W\to U$ sao cho $\bar T(v+W)=T(v)$ với mọi $v$. Nếu $T$ không bằng $0$ trên $W$ thì không có ánh xạ nào như vậy.
>
> **Định lý đẳng cấu thứ nhất.** Với mỗi ánh xạ tuyến tính $T:V\to U$, ánh xạ $\bar T(v+\ker T)=T(v)$ là một đẳng cấu $V/\ker T\cong\operatorname{im}T$.
>
> **Số chiều.** Nếu $V$ có số chiều hữu hạn thì $\dim V=\dim\ker T+\dim\operatorname{im}T$.

Ở đây $V$ và $U$ là hai không gian vector trên cùng một trường. $T:V\to U$ nghĩa là $T$ đưa vector của $V$ tới vector của $U$. Dấu gạch ngang trên đầu chỉ cũng cỗ máy ấy nhưng làm việc với lớp kề. Hai phần đầu không cần số chiều hữu hạn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\ker T$ | Những thay đổi mà mặt số không hay | Biết cỗ máy quên những gì |
| Các mẻ cho cùng một số | Một đường thẳng, một lớp kề của hạt nhân | Tả mọi nguyên nhân của một kết quả |
| $\bar T$ | Con số treo trên đường thẳng | Đọc kết quả từ lớp kề |
| Phép thử: có bằng $0$ trên $W$? | Mặt số đếm than cứng bị loại | Biết ánh xạ nào dùng được trên $V/W$ |
| $V/\ker T\cong\operatorname{im}T$ | Quên đi, rồi đổi tên | Hiểu mọi ánh xạ tuyến tính |
| Không gian con bù | Hai trục, trục nào cũng là bản sao | Không lẫn một lựa chọn với không gian thương |
| $S(\text{thấy})=S(\text{nhầm})$ | Bảy ngọn đèn | Sửa tín hiệu dù chưa biết tín hiệu |

## Thử nghĩ xem

1. Bà Gessolk nhìn thấy các đèn $1001110$. Nếu có nhiều nhất một ngọn bị nhầm thì đó là ngọn nào, và người ta đã gửi gì?
2. Cỗ máy $T(x,y,z)=(x+y,\,y+z)$ biến ba số thành hai số. Hạt nhân của nó là gì, các lớp kề trông ra sao, và $\mathbb R^3/\ker T$ là bản sao của không gian nào?
3. Cho $V$ là không gian mọi đa thức và $T(p)=p(2)$, giá trị tại $2$. Cả $V$ lẫn $\ker T$ đều vô hạn chiều. $V/\ker T$ lớn chừng nào?

::: {.answers}
**Lời giải.** 1. Các đèn 1, 4, 5 và 6 đang sáng. $001+100+101+110=110$, tức số sáu. Vậy đèn 6 bị nhầm, và người ta đã gửi $1001100$. 2. Từ $x+y=0$ và $y+z=0$ ta được các bội của $(1,-1,1)$. Các lớp kề là những đường thẳng theo hướng ấy. Cỗ máy đạt tới mọi cặp $(a,b)$, chẳng hạn từ $(a-b,b,0)$, nên $\mathbb R^3/\ker T\cong\mathbb R^2$, và $3-1=2$. 3. Hai đa thức nằm trong một lớp kề khi và chỉ khi chúng có cùng giá trị tại $2$. Số nào cũng là giá trị của một đa thức. Vậy $V/\ker T\cong\mathbb R$, có số chiều là $1$.
:::

## Ghi chú lịch sử

**Một kỳ cuối tuần mất trắng.** Năm 1947, Richard Hamming để máy tính của Bell Labs chạy một bài toán suốt cuối tuần. Đồng nghiệp đang chờ kết quả. Sáng thứ hai ông thấy có một lỗi đã xảy ra từ đầu phép tính, và ông chẳng có gì để đưa cho họ. Ông nghĩ: nếu máy nhận ra được rằng có lỗi thì hẳn cũng phải tìm ra được lỗi ở đâu. Mà mỗi ký hiệu chỉ là $0$ hoặc $1$, nên tìm ra chỗ sai cũng là sửa xong: số $0$ sai thì phải là $1$. Bài báo của ông về các mã biết phát hiện và sửa lỗi đăng tháng 4 năm 1950 trên tạp chí *Bell System Technical Journal*. Bảy ngọn đèn trong truyện này đi theo ý tưởng của ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Richard Wesley Hamming", MacTutor History of Mathematics Archive.*
