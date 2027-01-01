---
title: Hết bao nhiêu vải?
form: 2
quote: "Tôi bán vải ba mươi năm, chưa thấy ai trả lại hóa đơn vì tính rẻ quá bao giờ."
by: "Người bán vải, hôm thứ tư"
---

Bà Nell phàn nàn về tờ hóa đơn. Số tiền ít quá.

Người bán vải không biết phải làm gì với một lời phàn nàn như thế. Ông đã căng thước dây trên cỏ dưới chiếc lều tròn, từ cột tới mép được ba mét, mà $\pi\cdot3^2$ là $28{,}27$. Thế là ông ghi $28{,}27$ mét vuông vải. "Lều đứng trên chừng ấy đất mà," ông nói. Nhưng chiếc lều đâu có nằm trên cỏ như tấm khăn trải bàn. Vải dựng lên phía trên mặt cỏ, và cứ lên cao thêm một mét là lại tốn thêm vải.

![Hình 1. Người bán vải đã đo đường màu xanh. Bà Nell cần đường màu cam.](figs/01-vi.svg)

Tấm vải hôm thứ hai vốn rộng đúng bằng khoảnh cỏ, và khi cột dựng lên thì vải giãn ra. Giờ vải mỏng tới mức nhìn xuyên qua thấy cả mây. Vì thế bà Nell định may cho lều thêm một lớp vải chắc, không giãn, ghép từ nhiều mảnh nhỏ, và lớp vải này phải rộng bằng chiếc lều đang dựng. Vậy là bao nhiêu? Muốn đo dọc một sợi chỉ thì có thước dây. Muốn đo một tấm vải cong thì không có thước nào.

## Những tấm ván nhỏ

Bà Nell giở sổ mẫu tới trang hôm thứ ba. Ở mỗi chỗ có một tấm ván nhỏ áp vào lều, hai cạnh là hai mũi tên dọc hai sợi chỉ, và độ dài cây sào chính là diện tích tấm ván. Cây sào ở $(u;v)$ là $(u;v;1)$, nên dài $\sqrt{1+u^2+v^2}$.

Mọi người thử trên một mảnh trước đã: phần vải phía trên một mét vuông cỏ, từ $(1;1)$ tới $(2;2)$. Đặt ở đó một tấm ván, gắn tại góc $(1;1)$. Cây sào ở đấy dài $\sqrt3\approx1{,}73$, nên tấm ván rộng $1{,}73$ mét vuông. Nhưng càng ra xa vải càng dốc, và tấm ván nhanh chóng hở khỏi vải. Thế là họ chia mét vuông cỏ thành bốn ô vuông bằng nhau, cho mỗi ô một tấm ván riêng gắn ở góc gần cột nhất, rồi cộng bốn diện tích lại. Mỗi tấm ván này có diện tích bằng độ dài cây sào nhân với $\frac14$, vì khoảnh đất bên dưới chỉ còn một phần tư.

| Số tấm ván | Đất dưới mỗi tấm, m² | Tất cả các tấm cộng lại, m² |
|---:|---:|---:|
| $1$ | $1$ | $1{,}73$ |
| $4$ | $1/4$ | $2{,}05$ |
| $16$ | $1/16$ | $2{,}21$ |
| $100$ | $1/100$ | $2{,}30$ |
| $10\,000$ | $1/10\,000$ | $2{,}36$ |

![Hình 2. Cùng một mảnh vải dưới 1, 4 và 16 tấm ván, nhìn từ phía trước. Càng nhiều ván thì ván càng áp sát.](figs/02-vi.svg)

Các tổng dừng dần ở gần $2{,}37$. Không phải ngẫu nhiên. Tấm ván nào cũng chạm vào vải, và khe hở giữa ván với vải nhỏ đi nhanh hơn bản thân tấm ván; đó là cái bảng hôm thứ ba. Vậy sai số của mỗi tấm trở nên nhỏ so với chính tấm ấy, và mọi sai số cộng lại cũng trở nên nhỏ so với cả tổng.

Con số mà các tổng dừng lại được gọi là **diện tích mặt**. Nói bằng lời: lấy độ dài của từng cây sào, nhân với khoảnh đất hay mảnh vải phẳng tương ứng, rồi cộng tất cả lại. Đó là một tích phân kép như ở Chương 10:

$$A=\iint_D\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$

Hai dấu dài là tổng trên miền phẳng $D$ với những mảnh ngày càng nhỏ, còn hai vạch kép nghĩa là độ dài của mũi tên đứng giữa. Có một phép thử cho thấy cách tính này đúng: bức tường bán kính $2$, cao $2$, ở đâu cây sào cũng dài $2$, tính từ hai mũi tên $(-2\sin\theta;2\cos\theta;0)$ và $(0;0;1)$. Vậy tổng là $2\cdot(2\pi\cdot2)=8\pi$. Còn nếu trải bức tường ra thì được hình chữ nhật có hai cạnh $4\pi$ và $2$, cũng là $8\pi$.

Giờ tới cả chiếc lều. Mọi chỗ cách cột một khoảng $r$ đều có cây sào dài như nhau, $\sqrt{1+r^2}$, nên có thể chia mặt đất thành các vòng. Muốn tính tay để có câu trả lời đầu tiên thì ba vòng là đủ, mỗi vòng dùng cây sào ở giữa vòng:

| Vòng, tính từ cột | Đất, m² | Độ dài cây sào | Vải, m² |
|---|---:|---:|---:|
| $0$ tới $1$, giữa là $0{,}5$ | $3{,}14$ | $1{,}118$ | $3{,}51$ |
| $1$ tới $2$, giữa là $1{,}5$ | $9{,}42$ | $1{,}803$ | $16{,}99$ |
| $2$ tới $3$, giữa là $2{,}5$ | $15{,}71$ | $2{,}693$ | $42{,}29$ |
| cộng lại | $28{,}27$ | | khoảng $62{,}8$ |

![Hình 3. Ba vòng đất và phần lều đứng phía trên, tính bằng mét vuông. Vòng ngoài của lều dốc nhất và tốn nhiều vải nhất.](figs/03-vi.svg)

Chia vòng mịn hơn nữa thì tổng trở thành tích phân $\int_0^3\sqrt{1+r^2}\;2\pi r\,dr=\frac{2\pi}3(10\sqrt{10}-1)$, khoảng $64{,}1$. Người bán vải nhìn con số này, rồi nhìn con số của mình. Suýt nữa ông biếu không ba mươi sáu mét vuông vải.

## Quả bóng cắt lát

Ông không để bị hớ lần thứ hai. Tới chiếc lều quả bóng bán kính $2$, ông hỏi ngay bà Nell độ dài cây sào, và từ hôm thứ ba ta đã biết: $2^2\sin\varphi$. Tổng trên tấm vải hình chữ nhật là $2\pi\cdot2^2\int_0^\pi\sin\varphi\,d\varphi=2\pi\cdot2^2\cdot2=16\pi$, khoảng $50{,}3$ mét vuông. Với quả bóng bán kính $a$ thì được $4\pi a^2$, bằng bốn lần hình tròn cắt ngang qua tâm.

Alice muốn biết vì sao kết quả lại gọn thế. Cô cắt quả bóng thành năm lát cao bằng nhau. Lát trên cùng là một cái chỏm nhỏ, lát ở giữa là một cái đai rộng, vậy mà lát nào cũng cần đúng $10{,}05$ mét vuông.

![Hình 4. Quả bóng nằm trong một bức tường tròn vừa khít, cắt thành năm lát cao bằng nhau. Các con số là mét vuông vải, ghi trong hình tròn cho lát của quả bóng, ghi bên phải cho lát của bức tường.](figs/04-vi.svg)

Hãy lấy một lát rất mỏng ở góc nghiêng $\varphi$. Vòng của lát có bán kính $a\sin\varphi$, gần đỉnh thì nhỏ. Nhưng gần đỉnh vải lại nằm gần như ngang, nên muốn lên cao được chừng ấy thì dải vải phải rộng hơn nhiều: dải rộng $a\,d\varphi$ mà chỉ lên cao $a\sin\varphi\,d\varphi$. Nhân chu vi với bề rộng, $2\pi a\sin\varphi\cdot a\,d\varphi$, ta được $2\pi a$ nhân với chiều cao, không còn $\varphi$ nào. Gần đỉnh, vòng nhỏ làm mất bao nhiêu thì độ nghiêng bù lại bấy nhiêu. Vậy mỗi lát bóng tốn vải bằng lát tường bên cạnh, và cả quả bóng tốn bằng cả bức tường, $2\pi a\cdot2a$.

## Chiếc đèn gấp

Oliver cho rằng dùng sào là đi đường vòng. Ở Chương 3, ta đã đo một con đường cong bằng chuỗi đoạn thẳng ngắn: chấm điểm trên đường, nối lại, chấm thêm điểm, thế là ra đúng độ dài. Với vải thì cứ làm vậy bằng những tam giác phẳng nhỏ. Góc nào cũng nằm trên vải, tam giác ngày càng nhỏ, và chẳng cần tới tích có hướng nào. Cậu cược chuyện này bằng chồng bát sau bữa tiệc.

Cho chắc ăn, cậu chọn một thứ mà ai cũng biết diện tích: bức tường tròn bán kính $1$, cao $1$, diện tích $2\pi\approx6{,}28$. Cậu vẽ các vòng lên tường, mỗi vòng chấm tám điểm, cứ cách một vòng lại xoay đi nửa bước, rồi gấp giấy từ điểm này sang điểm kia. Được một chiếc đèn lồng rất xinh. Khi chỉ có một tầng, đèn gồm mười sáu tam giác. Rồi cậu thêm vòng vào.

![Hình 5. Bức tường tròn và những chiếc đèn của Oliver, tất cả vẽ cùng cỡ. Mọi góc của mọi tam giác đều nằm trên tường. Các con số là diện tích.](figs/05-vi.svg)

| Số tầng | Số tam giác | Diện tích mỗi tam giác | Diện tích chiếc đèn | Diện tích bức tường |
|---:|---:|---:|---:|---:|
| $1$ | $16$ | $0{,}384$ | $6{,}14$ | $6{,}28$ |
| $4$ | $64$ | $0{,}100$ | $6{,}40$ | $6{,}28$ |
| $16$ | $256$ | $0{,}0377$ | $9{,}65$ | $6{,}28$ |
| $64$ | $1024$ | $0{,}0297$ | $30{,}45$ | $6{,}28$ |

Một tầng thì hơi thiếu, bốn tầng thì hơi thừa, và tới đó Oliver vẫn còn hài lòng. Tới mười sáu tầng, cậu đếm lại số giấy. Tới sáu mươi tư tầng, cậu đã dùng gần gấp năm lần diện tích bức tường. Góc nào cũng ở đúng chỗ của mình, mà diện tích thì cứ thế chạy mất.

::: {.verse}
**Chiếc đèn gấp**

| Góc nào cũng chạm tường,
| Tớ đã dò từng chỗ.
| Tam giác nhỏ li ti
| Như hạt vừng, hạt đỗ.
|
| Mà giấy vẫn hết veo,
| Gấp bao nhiêu cũng thiếu:
| Chạm đủ cả ba góc
| Mà nằm thì sai kiểu.
:::

Alice ngắm dọc theo một tam giác duy nhất của chiếc đèn mười sáu tầng. Cạnh đáy nối hai điểm trên một vòng, cắt thẳng qua chỗ cong, nên điểm giữa của đáy lùi vào phía trong tường một khoảng $1-\cos22{,}5°\approx0{,}076$. Góc thứ ba ở vòng kế tiếp, lại nằm trên tường, nhưng chỉ cao hơn $\frac1{16}=0{,}0625$. Vậy mảnh giấy đi ra ngoài nhiều hơn đi lên cao. Giấy nằm nhiều hơn là đứng.

![Hình 6. Một tam giác của chiếc đèn mười sáu tầng. Nhìn từ trên xuống, ta thấy đáy cắt vào trong bao nhiêu. Nhìn từ bên, ta thấy tờ giấy ngả hẳn sang, và cây sào của giấy không cùng hướng với cây sào của tường.](figs/06-vi.svg)

Nếu tam giác đứng thẳng như bức tường thì chiều cao là $0{,}0625$, và cả $256$ tam giác cộng lại được $6{,}12$. Thực ra chiều cao đo dọc theo giấy là $\sqrt{0{,}0625^2+0{,}076^2}\approx0{,}0985$, và tổng thành $9{,}65$. Thêm tầng thì mỗi bước lên cao ngắn lại, nhưng phần lùi vào trong vẫn là $0{,}076$, vì mỗi vòng vẫn chỉ có tám điểm. Rốt cuộc các tam giác nằm gần như bẹp, tấm nọ chồng lên tấm kia như một chồng cổ áo.

![Hình 7. Bốn chiếc đèn so với bức tường. Tam giác nhỏ hơn thôi chưa đủ.](figs/07-vi.svg)

"Thế thì tớ chấm thêm điểm trên mỗi vòng," Oliver nói, "cho tam giác nhỏ hẳn đi." Cách này có ích, nếu số tầng không tăng quá nhanh. Với $m$ điểm trên mỗi vòng và $n$ tầng, đáy lùi vào khoảng $\frac{\pi^2}{2m^2}$, còn mỗi tầng cao $\frac1n$. Nếu $n=m$ thì phần lùi vào nhỏ hơn hẳn chiều cao một tầng, tam giác đứng thẳng dậy, và diện tích tiến tới $6{,}28$. Nếu $n=m^2$ thì hai thứ nhỏ đi nhanh như nhau, và diện tích tiến tới khoảng $31{,}6$. Nếu $n=m^3$ thì diện tích vượt qua mọi con số.

| $m$ | $n=m$ | $n=m^2$ | $n=m^3$ |
|---:|---:|---:|---:|
| $10$ | $6{,}88$ | $30{,}9$ | $302{,}6$ |
| $100$ | $6{,}29$ | $31{,}6$ | $3099{,}9$ |
| $1000$ | $6{,}28$ | $31{,}6$ | $31006{,}2$ |

Vậy các mảnh chạm vào vải thôi chưa đủ. Chúng còn phải nghiêng theo đúng độ nghiêng của vải, nghĩa là cây sào của chúng phải tiến dần tới cây sào của vải. Với ván của bà Nell, điều ấy có ngay từ đầu, vì tấm nào cũng vuông góc với cây sào ở đúng chỗ của mình. Với con đường ở Chương 3 thì điều ấy tự nhiên mà có: đoạn dây ngắn nối hai điểm trên một con đường trơn bao giờ cũng chỉ gần đúng theo hướng của con đường. Tam giác thì có thêm một cách nữa để ngã.

## Con đường đã đi

![Hình 8. Từ tờ hóa đơn quá rẻ tới lý do khiến chiếc đèn sai.](figs/08-vi.svg)

Người bán vải viết lại hóa đơn, $64{,}1$ mét vuông, và bà Nell trả tiền mà không phàn nàn nửa lời. Oliver được nhận lại chiếc đèn. Cậu nhận thêm ba trăm cái đĩa, để rửa vào tối thứ bảy sau bữa tiệc.

Ngày thứ tư kết thúc ở chỗ nấu ăn. Một nồi súp đặt dưới một cánh buồm nhỏ, và hơi nước bốc lên. Tới tối, mép dưới của cánh buồm chỉ hơi ẩm, còn trên đỉnh thì ướt sũng. Có bao nhiêu vải thì giờ đã đếm được. Nhưng nước ở mỗi chỗ một khác, thì đếm làm sao?

## Bí mật toán học

> **Diện tích mặt.** Cho $\mathbf r$ trên $D$ là một mặt chính quy ở bên trong mép của $D$. Diện tích của mặt là
>
> $$A=\iint_D\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv,\qquad dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$
>
> **Đồ thị** của $f$ trên $D$: $\ A=\iint_D\sqrt{1+f_x^2+f_y^2}\,dx\,dy$, không nhỏ hơn diện tích của $D$.
>
> **Mặt tròn xoay** từ đường có khoảng cách $g$ và độ cao $h$: $\ A=2\pi\int_a^b g\,\sqrt{(g')^2+(h')^2}\,ds$.
>
> **Mặt cầu** bán kính $a$: $\ A=4\pi a^2$. Phần nằm giữa hai độ cao cách nhau $H$ có diện tích $2\pi aH$.
>
> **Chiếc đèn.** Với $m$ điểm trên mỗi vòng và $n$ tầng, $A(m;n)=2m\sin\frac\pi m\sqrt{1+n^2\bigl(1-\cos\frac\pi m\bigr)^2}$. Mọi góc nằm trên tường, vậy mà diện tích không nhất thiết tiến tới $2\pi$.

Hãy đọc $dS$ là "một mảnh vải nhỏ", còn $du\,dv$ là "khoảnh đất phẳng nhỏ ứng với mảnh ấy". Công thức dùng cây sào chính là định nghĩa diện tích của chúng ta. Có hai điều ta tạm tin: tổng các tấm ván luôn dừng lại ở một số, vì độ dài cây sào thay đổi liên tục, và các tam giác trên một mặt trơn cho đúng diện tích nếu cây sào của chúng tiến tới cây sào của mặt.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ dài cây sào | Một tấm ván trên một ô đất | Đổi đất thành vải |
| Tổng các tấm ván | 1,73; 2,05; 2,21; 2,30 | Định nghĩa diện tích của mặt cong |
| Các vòng | Ba vòng trên chiếc lều | Cộng những gì tròn |
| Lát bằng nhau | Quả bóng trong bức tường | Nhớ $4\pi a^2$ |
| Chiếc đèn | Một chồng cổ áo | Không tin riêng mấy cái góc |

## Thử nghĩ xem

1. Cái nón nhọn chỗ nào cũng có độ dốc $1$ và đứng trên một hình tròn bán kính $2$. May nón hết bao nhiêu vải?
2. Một quả cam được cắt thành các lát dày bằng nhau. Lát nào nhiều vỏ nhất?
3. Vì sao chiếc đèn một tầng lại có thể quá nhỏ, trong khi tờ giấy gấp mười sáu tầng thì quá lớn?

::: {.answers}
**Lời giải.** 1. Cây sào ở đâu cũng dài $\sqrt{1+1}=\sqrt2$, dốc về hướng nào cũng vậy. Vậy vải bằng $\sqrt2$ lần đất, $\sqrt2\cdot4\pi\approx17{,}8$ mét vuông. 2. Không lát nào cả, nếu quả cam tròn đúng như quả bóng: vỏ của mỗi lát bằng $2\pi a$ nhân với bề dày. Hai lát đầu trông ít vỏ chỉ vì mặt cắt của chúng nhỏ. 3. Có hai thứ kéo ngược nhau. Đáy của mỗi tam giác ngắn hơn cung tròn tương ứng, và điều đó làm chiếc đèn nhỏ đi. Độ ngả thì làm chiếc đèn lớn lên. Khi chỉ có một tầng, các tam giác đứng gần như thẳng, nên điều thứ nhất thắng.
:::

## Ghi chú lịch sử

**Lỗi trong cuốn sách hay.** Quy tắc của Oliver từng nằm trong cuốn giáo trình mà ai cũng dùng. Trong sách ấy, nhà toán học Pháp Serret định nghĩa diện tích của mặt cong bằng những mặt phẳng nhỏ có các góc nằm trên mặt. Năm 1882, chàng trai Giuseppe Peano sắp dạy trang này cho lớp của mình ở Torino thì nhận ra là sai. Anh nói với giáo sư già Genocchi, người mà anh đang dạy thay. Genocchi đã biết rồi. Năm trước, Hermann Schwarz đã báo cho ông, và có lẽ Schwarz là người đầu tiên thấy lỗi này. Đến nay chiếc đèn gấp vẫn mang tên Schwarz.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics.*

**Ngôi mộ dưới bụi gai.** Hơn hai nghìn năm trước, Archimedes đã biết diện tích mặt của quả bóng bằng bốn lần hình tròn cắt qua tâm. Đặt quả bóng vào một cái trống vừa khít thì quả bóng bằng hai phần ba cái trống, về thể tích, và về cả diện tích nếu tính luôn nắp và đáy. Ông thích kết quả này đến mức muốn có một quả cầu và một hình trụ trên mộ mình. Năm 75 trước Công nguyên, Cicero, một người La Mã, đi tìm ngôi mộ ở Sicilia. Gai mọc kín cả, và nhô lên trên bụi gai, ông thấy quả cầu với hình trụ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Archimedes of Syracuse", MacTutor History of Mathematics.*
