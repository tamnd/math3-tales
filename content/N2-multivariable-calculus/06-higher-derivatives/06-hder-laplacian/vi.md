---
title: Mặt ao đóng băng
form: 2
quote: "Người ta hỏi ý kiến riêng của tôi. Tôi lấy trung bình của hàng xóm mà thưa, ai cũng khen phải."
by: "Một ngôi nhà ở giữa làng"
---

Cả cuốn sổ rộng như thế, vậy mà giọt canh đậu rơi trúng đúng con số duy nhất chưa ai kịp chép lại. Lần này là cuốn sổ ghi chép về cái ao. Trên mặt ao đóng băng phía trên nhà gỗ có 25 cây cọc, xếp thành năm cột và năm hàng. Ở mỗi cọc, bác canh tuyết đã đọc nhiệt kế. Bác lấy âm ba độ làm mốc rồi ghi băng ở đó ấm hơn mốc mấy phần mười độ. Số âm nghĩa là lạnh hơn mốc.

Giọt canh nằm ngay giữa trang, ở cột 3, hàng 2. Oliver, người vừa cầm thìa, đã đi tìm ủng, vì ra ao rồi quay về mất một tiếng đồng hồ.

"Quanh giọt canh là những số nào?" giáo sư Abel hỏi.

Cô bé Alice đọc lên: phía đông 12, phía tây 0, phía bắc 0, phía nam 8. "Thế thì dưới giọt canh là số 5," cô nói. Oliver vẫn cứ đi. Một tiếng sau, cậu trở về với cái mũi đỏ ửng và con số 5.

![Hình 1. Trang sổ của cái ao, có giọt canh ở cột 3, hàng 2. Bốn số tô màu là bốn số đứng cạnh.](figs/01-vi.svg)

## Vào bao nhiêu, ra bấy nhiêu

Alice đã tự hỏi xem nhiệt đi đâu. Ao đóng băng đến tận đáy và nằm dưới một lớp tuyết dày. Ta coi như nhiệt không thoát lên cũng không truyền xuống, mà chỉ đi theo mặt băng, giữa những cọc cạnh nhau. Nhiệt đi từ chỗ ấm sang chỗ lạnh, và chênh lệch gấp đôi thì nhiệt đi qua cũng gấp đôi. Trên bờ có chỗ lúc nào cũng ấm, vì ở đó có mạch nước ngầm, và có chỗ lúc nào cũng lạnh. Nhưng đã mấy tuần nay chẳng có gì thay đổi, các con số vẫn y nguyên.

Như vậy, ở mỗi cọc phía trong, nhiệt đến bao nhiêu thì phải đi bấy nhiêu. Nếu không, chỗ ấy đã ấm lên hoặc lạnh đi.

| Bên cạnh số 5 | Con số | Chênh lệch | Nhiệt |
|---|---:|---:|---|
| phía đông | 12 | 7 | đi vào |
| phía nam | 8 | 3 | đi vào |
| phía tây | 0 | −5 | đi ra |
| phía bắc | 0 | −5 | đi ra |
| tổng cộng | 20 | 0 | không dư |

Gọi số ở giữa là $m$ thì tổng bốn chênh lệch là $12+8+0+0-4m$, và tổng ấy phải bằng 0. Vậy $m$ bằng một phần tư tổng bốn số. Trên mặt băng đã yên, con số ở mỗi cọc phía trong là trung bình của bốn số bên cạnh, dù đó là những số nào. Giọt canh có rơi vào một cọc khác ở phía trong thì Alice cũng tính như vậy.

![Hình 2. Cây cọc mang số 5. Đi vào là 7 và 3, đi ra là 5 và 5.](figs/02-vi.svg)

## Những con số không yên được

Oliver thử cả chín cọc phía trong, và cọc nào cũng đúng. Rồi cậu tìm ra quy luật của trang sổ: ở cột $x$, hàng $y$ là số $x^2-y^2$. Thế là cậu viết một trang sổ của riêng mình, với dấu cộng. Theo $x^2+y^2$ thì cột 3, hàng 2 mang số 13. Bốn số bên cạnh là 20, 8, 18 và 10, trung bình là 14.

"Chắc tớ cộng nhầm rồi," Oliver nói. Cậu không nhầm. Cậu đã bịa ra một mặt băng không thể giữ nguyên như thế. Nhiệt đến cọc này nhiều hơn nhiệt đi khỏi, nên số 13 sẽ bắt đầu tăng.

Hay tại các cọc đứng xa nhau quá? Ta thử lấy bốn chỗ bên cạnh ở khoảng cách $s$, với $s=1$ là khoảng cách giữa hai cọc. Khi ấy phía đông và phía tây có $(x+s)^2$ và $(x-s)^2$, cộng lại là $2x^2+2s^2$. Phía bắc và phía nam thì được $2y^2+2s^2$. Với dấu trừ của $x^2-y^2$, hai phần $2s^2$ bù nhau vừa hết, và trung bình đúng bằng $x^2-y^2$. Với dấu cộng thì hai phần ấy dồn lại, và trung bình lớn hơn số ở giữa đúng một lượng $s^2$.

| Khoảng cách | Trung bình quanh số 5 của $x^2-y^2$ | Trung bình quanh số 13 của $x^2+y^2$ |
|---:|---:|---:|
| 1 | 5 | 14 |
| 1/2 | 5 | 13,25 |
| 1/10 | 5 | 13,01 |

Ở cột cuối, trung bình lệch 1, rồi 0,25, rồi 0,01. Phần lệch nhỏ dần, nhưng khoảng cách cũng nhỏ dần. Đem phần lệch chia cho $s^2$, tức là cho 1, 0,25 và 0,01, thì lần nào cũng được 1. Vậy mỗi chỗ trên mặt đất này có một con số riêng, khoảng cách nào cũng cho ra số ấy.

## Hai độ cong

Vẽ các con số thành độ cao thì ta thấy con số ấy từ đâu mà có. Dọc theo đường từ tây sang đông có 0, 5 và 12. Chính giữa 0 và 12 là 6. Vậy nếu căng một sợi dây thẳng giữa hai số hai bên thì số ở giữa nằm dưới dây 1 đơn vị: theo hướng này mặt đất cong lên như cái bát. Dọc theo đường từ nam lên bắc có 8, 5 và 0. Chính giữa là 4, nên số ở giữa nhô lên trên dây 1 đơn vị. Theo hướng này mặt đất cong xuống như chiếc mũ. Trung bình của 6 và 4 lại là 5.

![Hình 3. Hai mặt cắt qua chỗ mang số 5. Sợi dây giữa hai số bên cạnh nằm cao hơn 1 ở hình trái và thấp hơn 1 ở hình phải.](figs/03-vi.svg)

Số 13 của Oliver thì theo hướng nào cũng nằm dưới dây 1 đơn vị, chẳng có gì bù cho nhau.

![Hình 4. Cũng hai mặt cắt ấy, qua số 13 của Oliver. Cả hai lần sợi dây đều nằm cao hơn 1.](figs/04-vi.svg)

Ở mục 6.1, ba độ cao liên tiếp cho ta độ cong, bằng cách lấy mức lên thứ hai trừ mức lên thứ nhất. Tính ra thì đó là tổng hai độ cao ngoài, trừ hai lần độ cao giữa, rồi chia cho $s^2$. Với $s$ nhỏ dần, ta được đạo hàm cấp hai. Làm một lần cho đông và tây, một lần cho bắc và nam, rồi cộng hai kết quả:

$$\frac{\text{tổng bốn số}-4\cdot\text{số giữa}}{s^2}\ \longrightarrow\ f_{xx}+f_{yy}.$$

Tổng hai độ cong gọi là **Laplacian** của $f$ và được viết là $\Delta f$. Ký hiệu $\Delta$ là chữ cái Hy Lạp "đen-ta", ở đây không mang nghĩa hiệu số như ở những chỗ khác. Khi $s$ nhỏ, trung bình của bốn số lớn hơn số ở giữa khoảng $\frac{s^2}4\,\Delta f$. Cái bát của Oliver có $\Delta f=2+2=4$, tức là lệch $s^2$, đúng như ta vừa thấy. Với các con số của cái ao, ta được $2-2=0$.

Nếu hàm số thuộc lớp $C^2$ và $\Delta f=0$ ở mọi chỗ trong một miền thì ta gọi đó là **hàm điều hòa** trên miền ấy. Nhiệt độ trên mặt băng đã yên là một hàm số như vậy.

## Bù nhau chưa phải là phẳng

Có người sẽ nghĩ mặt đất không cong thì phải là tấm ván phẳng. Nhưng ở đây chỉ có tổng hai độ cong bằng 0. Mặt đất $x^2-y^2$ cong lên về phía đông và tây, cong xuống về phía bắc và nam, ở chỗ nào cũng cong lên bao nhiêu thì cong xuống bấy nhiêu. Trông như một cái yên ngựa kéo dài mãi.

![Hình 5. Mặt đất có độ cao x² − y². Dọc đường xanh, mặt đất lên cao về cả hai phía, dọc đường cam thì xuống thấp về cả hai phía.](figs/05-vi.svg)

| Hàm số | Cong về đông | Cong về bắc | Tổng |
|---|---:|---:|---:|
| $3x+5y$ | 0 | 0 | 0 |
| $xy$ | 0 | 0 | 0 |
| $x^3-3xy^2$ | $6x$ | $-6x$ | 0 |
| $e^x\cos y$ | $e^x\cos y$ | $-e^x\cos y$ | 0 |
| $x^3+y^3$ | $6x$ | $6y$ | $6x+6y$ |

Hàm số thứ tư chính là hàm số Alice đã xếp vào các ngăn kéo ở mục 6.5. Tại $(0;\ 0)$, hàm số có giá trị 1. Thế mà bốn chỗ cách đó một đơn vị lại có trung bình 1,0417. Quy luật của mặt băng hỏng rồi chăng? Laplacian nói về những bước nhỏ dần, còn trên một bước có độ dài hẳn hoi thì độ cong có thể thay đổi dọc đường. Ở khoảng cách 0,1, trung bình là 1,0000042. Theo đa thức Taylor ở mục 6.5, các số hạng bậc một và bậc ba bù nhau vừa hết, vì hai bên đều có một chỗ bên cạnh. Các số hạng hỗn hợp bằng 0, vì mỗi chỗ bên cạnh chỉ lệch theo một hướng. Nếu $\Delta f=0$ thì sớm nhất cũng đến bậc bốn mới còn lại số hạng, nên phần lệch nhỏ đi như $s^4$. Hàm số $x^2-y^2$ không có số hạng bậc bốn, và trung bình đúng tuyệt đối ở mọi khoảng cách.

Trong không gian có ba độ cong và sáu chỗ bên cạnh. Ví dụ nổi tiếng nhất là $\frac1r$, với $r$ là khoảng cách đến một điểm. Tại $(1;\ 0;\ 0)$, ba độ cong là 2, $-1$ và $-1$. Ở bên ngoài một quả cầu nặng, thế hấp dẫn bằng một số cố định nhân với $\frac1r$. Điện thế quanh một điện tích nhỏ cũng vậy. Còn lực thì là độ dốc của thế, và thay đổi như $\frac1{r^2}$.

## Chỗ ngồi tốt nhất để ăn canh

Lần sau, Oliver muốn ăn canh ở chỗ ấm nhất trên ao, và thật xa mọi cuốn sổ. Chắc là ở giữa, cậu nghĩ, vì đó là chỗ cách xa bờ lạnh nhất.

Giả sử có một cọc phía trong mang số lớn nhất. Bốn số bên cạnh không số nào lớn hơn, mà trung bình của chúng lại bằng đúng số ấy. Vậy cả bốn phải cùng bằng số ấy. Rồi những số bên cạnh bốn số này cũng thế, và cứ vậy cho đến khi ra tới mép. Vì thế, số lớn nhất bao giờ cũng có mặt trên mép. Số nhỏ nhất cũng vậy.

![Hình 6. Càng ấm thì màu cam càng đậm. Số lớn nhất 25 và số nhỏ nhất −15 đều nằm trên mép.](figs/06-vi.svg)

Với những chỗ nằm giữa các cọc thì phải nghĩ thêm một chút. Ở chỗ cao nhất của một mặt đất, không hướng nào cong lên được, nên tổng hai độ cong không lớn hơn 0. Bây giờ lấy mặt đất điều hòa, cộng thêm một cái bát rất nông, chẳng hạn $0{,}001\,(x^2+y^2)$. Hai độ cong của bát đều là 0,002, nên tổng hai độ cong bây giờ là 0,004 ở mọi chỗ. Số ấy lớn hơn 0, nên chỗ cao nhất của mặt đất mới phải nằm trên mép. Thay 0,001 bằng 0,0001 hay một số nhỏ hơn nữa thì vẫn thế, mà mặt đất mới gần như chẳng khác mặt đất cũ. Do đó, ở phía trong, mặt đất điều hòa không có chỗ nào cao hơn chỗ cao nhất trên mép. Người ta gọi đó là **nguyên lý cực đại**.

Từ đây rút ra được một điều có ích. Giả sử hai cái ao có các số trên mép giống hệt nhau, và cả hai đều đã yên. Ở mỗi cọc, ta lấy hiệu của hai số. Các hiệu này cũng là trung bình của bốn hiệu bên cạnh, còn trên mép thì bằng 0. Vậy hiệu lớn nhất và hiệu nhỏ nhất đều bằng 0, tức là bên trong hai cái ao cũng giống nhau. Vậy các số trên mép quyết định cả chín số phía trong. Bốn cọc ở góc thậm chí không cần đến, vì chúng không đứng cạnh cọc nào phía trong.

Nhưng làm sao tìm được chín số, khi số nào cũng phải hỏi bốn số bên cạnh? Ta ghi tạm những số bất kỳ ở phía trong, rồi thay mỗi số bằng trung bình của bốn số bên cạnh, hết lượt này đến lượt khác. Các số sẽ tiến mỗi lúc một gần đến những số đúng. Trong xưởng của chương này, bạn có thể làm thử. Người ta cũng làm như vậy để tính nhiệt độ trong lòng một bức tường, hay điện thế trong khoảng giữa hai dây dẫn.

Cọc ấm nhất nằm ở góc đông nam, cạnh mạch nước ngầm. Khi Oliver bưng bát canh tới, mèo Euclid đã nằm đó từ lâu và đang nhìn bát canh.

## Con đường đã đi

![Hình 7. Từ một giọt canh trên trang sổ đến cái mép biết hết bên trong.](figs/07-vi.svg)

Trên trang sổ có giọt canh, bây giờ đã có số 5 do Alice viết, và bên dưới là mấy dòng:

::: {.verse}
**Chỗ ở giữa**

| Đông, nam hơi ấm đi vào,
| Phía tây, phía bắc lúc nào cũng ra.
| Vào, ra bằng đúng nhau mà,
| Lấy trung bình cộng, thế là biết ngay.
| Đông tây ngửa tựa bàn tay,
| Bắc nam úp xuống, thế này bù nhau.
| Tìm nơi ấm nhất ở đâu?
| Đừng ra giữa kiếm cho lâu, nhọc lòng.
| Sát bờ, cạnh mạch nước trong,
| Mèo ta cuộn ngủ, đuôi cong chấm cằm.
:::

Bác canh tuyết nhận lại cuốn sổ rồi lật sang trang khác, trang có tấm bản đồ lớn của nhà gỗ. Trên ngọn núi ấy, hai độ cong không buộc phải bù nhau, nên có đỉnh, có chỗ trũng, có đèo. "Cứ cho là cháu đứng trong sương mù," bác nói, "và tấm biển ghi về đông 0, về bắc 0. Nhìn bốn con số còn lại, làm sao cháu biết mình đang đứng ở chỗ nào trong ba chỗ ấy?"

## Bí mật toán học

> Cho $f$ là hàm số thuộc lớp $C^2$ trên một miền mở của $\mathbb R^n$. **Laplacian** của $f$ là
>
> $$\Delta f=\frac{\partial^2f}{\partial x_1^2}+\cdots+\frac{\partial^2f}{\partial x_n^2}.$$
>
> Đó là tổng các số trên đường chéo chính của ma trận Hesse, gọi là vết của ma trận ấy. Phép lấy tổng này gọi là toán tử Laplace. Nếu $\Delta f=0$ trên cả miền thì $f$ là **hàm điều hòa** trên miền ấy. Phương trình $\Delta f=0$ gọi là phương trình Laplace.
>
> **Bốn chỗ bên cạnh.** Trong mặt phẳng, gọi $S$ là tổng các giá trị tại $(a\pm s;\ b)$ và $(a;\ b\pm s)$. Khi ấy
>
> $$\frac{S-4f(a;\ b)}{s^2}\to\Delta f(a;\ b)\quad\text{khi }s\to0.$$
>
> Nếu $f$ thuộc lớp $C^4$ thì sai số nhiều nhất là $\frac{Ms^2}6$. Ở đây $M$ là một số mà $|f_{xxxx}|$ và $|f_{yyyy}|$ không vượt quá trên đường đến bốn chỗ bên cạnh.
>
> **Nguyên lý cực đại.** Cho $f$ liên tục trên một miền đóng, bị chặn, và điều hòa ở phía trong. Khi ấy $f$ đạt giá trị lớn nhất và giá trị nhỏ nhất trên mép của miền.

Cách đọc các ký hiệu: $\Delta$ là tổng các độ cong theo hướng của mọi trục. $\mathbb R^n$ là không gian gồm mọi dãy $n$ số. $a\pm s$ chỉ hai số $a+s$ và $a-s$. Mũi tên $\to$ nghĩa là "tiến về".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mặt băng đã yên | Số 5 giữa 12, 0, 0 và 8 | Tìm lại con số bị mất từ bốn số bên cạnh |
| Laplacian | Dây nằm cao hơn chỗ giữa bao nhiêu, cộng cả hai hướng | Biết nhiệt đang đến hay đang đi |
| Hàm điều hòa | Một bên cong lên, một bên cong xuống | Mô tả nhiệt độ đã yên, hay điện thế quanh một điện tích |
| Bước ngắn dần | 1,0417 rồi 1,0000042 | Tính toán trên một lưới cọc |
| Nguyên lý cực đại | Con mèo nằm cạnh mạch nước ngầm | Chỉ cần tìm chỗ ấm nhất trên mép |
| Mép quyết định bên trong | 12 cọc trên mép quyết định chín cọc phía trong | Biết bên trong mà không phải vào |

## Thử nghĩ xem

1. Trên mặt băng đã yên, một cọc mang số 4, và ba cọc bên cạnh mang các số 7, 3 và 2. Cọc thứ tư bên cạnh mang số mấy?
2. Hàm số $x^4-y^4$ có điều hòa không? Hãy xem hai chỗ $(1;\ 1)$ và $(2;\ 1)$.
3. Ở đâu đó phía trong ao có một ngọn đèn bị vùi trong băng. Đèn cứ cháy mãi, và sau một thời gian thì nhiệt độ không thay đổi nữa. Ở chỗ ấy, Laplacian của nhiệt độ lớn hơn hay nhỏ hơn 0?

::: {.answers}
**Lời giải.** 1. Bốn lần 4 là 16, và $16-7-3-2=4$. Cọc thứ tư cũng mang số 4. 2. Không. Hai độ cong là $12x^2$ và $-12y^2$. Tại $(1;\ 1)$ chúng bù nhau vừa hết, nhưng tại $(2;\ 1)$ tổng là $48-12=36$. Hàm điều hòa thì tổng phải bằng 0 trên cả miền. 3. Nhỏ hơn 0. Ngọn đèn đem thêm nhiệt đến, nên nhiệt theo mặt băng đi ra phải nhiều hơn đi vào. Chỗ ấy ấm hơn trung bình của bốn chỗ bên cạnh, và nếu vẽ nhiệt độ thành độ cao thì tính chung ở đó mặt đất cong xuống như chiếc mũ.
:::

## Ghi chú lịch sử

**Cuốn lịch cũ.** Ký hiệu $\Delta$ cho tổng các độ cong do Robert Murphy đưa vào năm 1833, trong một cuốn sách về điện. Ông là con một người thợ giày ở Mallow, nước Ireland. Năm mười một tuổi, ông bị xe cán phải và nằm liệt giường một năm, rồi trong thời gian đó học toán từ một cuốn lịch cũ. Sau đó cậu bé giải các bài toán trên báo và chỉ ký tên là "Mallow". Người thầy giáo ra đề bèn đến tận nơi tìm vị thiên tài giấu tên, và gặp một chú bé chống nạng. Còn phương trình $\Delta f=0$ thì mang tên Laplace, dù người ta đã biết phương trình này từ trước thời của ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Robert Murphy" và "Pierre-Simon Laplace", MacTutor; J. Miller, "Earliest Uses of Symbols of Calculus".*
