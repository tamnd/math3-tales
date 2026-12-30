---
title: Âu nước không chịu yên
form: 2
quote: "Pho mát khô ở hồi chuông 3, hồi 5, hồi 7 và hồi 9. Không hiểu ông ấy còn phàn nàn gì."
by: "Văn phòng cảng, chỉ đến kiểm tra vào giờ lẻ"
---

Miếng pho mát của ông Kolumm lại ướt. Nhà ông nằm ngay trên âu thứ mười một, nên cái âu cũng là hầm chứa đồ ăn của ông. Pho mát để được lâu nhất ở chỗ không khí mát ngay trên mặt nước. Nhưng không được để nó ướt, mà ở âu thứ mười một thì nước chẳng bao giờ đứng yên.

Ngày trước có ai đã sơn một vạch ngang trên tường. Ông Kolumm đo từ vạch sơn ấy: phía trên mang dấu cộng, phía dưới mang dấu trừ. Ở các hồi chuông lẻ, nước nằm dưới vạch sơn, ở các hồi chẵn thì nằm trên. Vào hồi chuông thứ $n$, mặt nước cách vạch sơn $1+\frac1n$ mét.

| Hồi chuông $n$ | Vạch phấn $a_n$ (m) |
|---:|---:|
| 1 | −2,000 |
| 2 | 1,500 |
| 3 | −1,333 |
| 4 | 1,250 |
| 5 | −1,200 |
| 6 | 1,167 |

Ở đây không cái nĩa nào vừa, vì mỗi vạch luôn cách vạch kế tiếp hơn hai mét. Vậy là mực nước này không có giới hạn. Điều đó đúng, nhưng chẳng giúp gì cho một người đang cầm miếng pho mát. Ông Kolumm cần hai con số. Ông muốn biết có thể đóng cái kệ thấp đến đâu mà nó vẫn khô. Ông còn một cái xô buộc dây để múc nước pha trà. Dây có thể ngắn đến đâu mà xô vẫn chạm được nước, kể cả khi nước xuống thấp?

![Hình 1. Căn hầm trên âu thứ mười một với các vạch của sáu hồi chuông đầu. Kệ thì muốn thấp, dây thì muốn ngắn.](figs/01-vi.svg)

## Vạch cao nhất còn chưa đến

Có thể đóng kệ ở độ cao $1{,}5$ mét, ngang với vạch cao nhất trong tất cả. Nước không bao giờ vượt quá chỗ đó. Nhưng hồi chuông 2 đã qua, và một vạch cao như thế không trở lại nữa. Nếu ông Kolumm đợi qua hồi 2 mới đóng kệ thì $1{,}25$ là đủ. Qua hồi 4 thì chỉ cần $1{,}167$. Càng đợi lâu, kệ càng được đóng thấp.

Vì thế, ở mỗi hồi chuông $n$, ta hãy hỏi vạch cao nhất trong số những vạch *còn chưa đến*, kể cả vạch của chính hồi $n$. Ta gọi độ cao ấy là $S_n$. Còn để lo cho cái xô, ta hỏi vạch thấp nhất còn chưa đến. Đó là $I_n$.

| Hồi $n$ | Vạch | Cao nhất từ đây trở đi, $S_n$ | Thấp nhất từ đây trở đi, $I_n$ |
|---:|---:|---:|---:|
| 1 | −2,000 | 1,500 | −2,000 |
| 2 | 1,500 | 1,500 | −1,333 |
| 3 | −1,333 | 1,250 | −1,333 |
| 4 | 1,250 | 1,250 | −1,200 |
| 5 | −1,200 | 1,167 | −1,200 |
| 6 | 1,167 | 1,167 | −1,143 |

Hãy đọc cột thứ ba từ trên xuống. Các vạch nhảy lên nhảy xuống, còn cột này thì không lần nào tăng. Đó không phải chuyện may rủi. Cứ qua một hồi chuông, số vạch còn chưa đến bớt đi một, mà không có vạch nào thêm vào. Khi lấy bớt khỏi một nhóm số, số lớn nhất của nhóm chỉ có thể giữ nguyên hoặc nhỏ đi. Cũng vì lẽ ấy mà cột cuối không lần nào giảm.

Bây giờ thì âu thứ nhất, nơi nước chỉ đi về một phía, lại có ích cho ta. $S_n$ giảm, nhưng không thể giảm mãi, vì nó luôn nằm trên mọi vạch thấp. Vậy nó có giới hạn. Giới hạn ấy gọi là **giới hạn trên** của dãy, viết tắt là $\limsup$. Ở đây $S_n$ bằng $1$ cộng thêm một chút, và chút ấy tiến về $0$, nên

$$\limsup_{n\to\infty}a_n=1,\qquad\liminf_{n\to\infty}a_n=-1.$$

Số thứ hai là **giới hạn dưới**, tức giới hạn của $I_n$. Ta chẳng đòi hỏi gì ở mực nước, ngoài việc nó nằm giữa hai độ cao cố định. *Dãy bị chặn nào cũng có hai số này*, kể cả dãy bồn chồn nhất.

Còn một điều nhỏ cần nói thêm. Giả sử các độ cao còn chưa đến là $0{,}9$, rồi $0{,}99$, rồi $0{,}999$ và cứ thế tiếp tục. Khi đó không độ cao nào là cao nhất. Trong trường hợp ấy, $S_n$ là độ cao thấp nhất mà không vạch nào vượt qua, tức là cận trên đúng. Hiểu như vậy thì câu trên đúng cho mọi dãy bị chặn.

![Hình 2. Các vạch nhảy qua nhảy lại giữa hai đường bậc thang. Đường trên chỉ đi xuống, đường dưới chỉ đi lên.](figs/02-vi.svg)

## Cú nhảy

Vào hồi chuông 6, cậu Oliver đứng trên cầu thang hầm và nhảy xuống âu. Cậu muốn xem dưới đáy có gì. Nước bắn lên tận ba mét. Ông Kolumm quen đánh dấu ở chỗ tường còn ướt, thế là trong danh sách có thêm một vạch ở độ cao $3$.

Chuyện ấy làm thay đổi những gì? Vạch cao nhất từ trước tới nay là $3$ chứ không còn là $1{,}5$. Với các hồi từ 1 đến 6, vạch cao nhất còn chưa đến cũng là $3$. Nhưng từ hồi 7 trở đi, $S_n$ vẫn y như cũ, và giới hạn của nó cũng vậy. $\limsup$ không hề để ý đến Oliver.

Cậu có nhảy một nghìn lần thì cũng thế thôi, vì một nghìn vẫn là hữu hạn. Cận trên đúng của tất cả các vạch là một *kỷ lục*. Chỉ một buổi tối cũng đủ lập ra nó. Giới hạn trên thì là một *thói quen*. Nó cho biết nước cứ trở đi trở lại đến độ cao nào, còn chuyện gì chỉ xảy ra một số hữu hạn lần thì nó quên hết.

![Hình 3. Khi có cú nhảy ở hồi 6. Đường bậc thang phía trên thay đổi cho đến hồi 6, sau đó lại như cũ.](figs/03-vi.svg)

::: {.verse}
**Kỷ lục và thói quen**

| Một lần nước vọt ngang vai,
| Là do có cậu nhảy hai chân vào.
| Một lần, rồi chẳng lần nào,
| Kệ mà treo đó thì cao quá trời.
|
| Thói quen nước vẫn tới nơi,
| Cách hồi lại đến, chẳng ngơi bao giờ.
| Nhích lên một chút, rồi chờ:
| Kệ khô, pho mát, ai ngờ, vẫn thơm.
:::

## Đúng một mét

Ông Kolumm nghe nói "một mét" là đi lấy búa ngay. Ông đóng cái kệ ở độ cao đúng bằng $1$. Đến hồi 8 pho mát ướt, hồi 10 lại ướt, hồi 12 cũng vậy. Tận hồi 1000, nước vẫn còn cao hơn kệ một milimét.

Thói quen không phải là bức tường. Ta hãy đếm xem nước vượt lên trên cái kệ mấy lần.

| Độ cao của kệ (m) | Nước lên cao hơn kệ |
|---:|---|
| 1,3 | một lần, ở hồi 2 |
| 1,2 | hai lần |
| 1,1 | 4 lần |
| 1,05 | 9 lần |
| 1 | lặp lại mãi |
| 0,9 | lặp lại mãi |

Bảng này cho thấy làm sao nhận ra giới hạn trên từ chính các vạch. Lấy một độ rộng $\varepsilon>0$ bất kỳ, bằng bàn tay hay bằng sợi tóc.

- Nước lên cao hơn $L+\varepsilon$ chỉ một số hữu hạn lần. Vậy từ một hồi chuông nào đó, nước luôn ở dưới mức ấy.
- Nước lên cao hơn $L-\varepsilon$ hết lần này đến lần khác, không bao giờ thôi.

Chỉ có một số $L$ làm được cả hai việc, và đó là giới hạn trên. Dòng đầu nói rằng thói quen không cao hơn $L$, dòng sau nói rằng nó không thấp hơn. Còn ngay tại độ cao $L$ thì sao, hai dòng ấy để ngỏ. Ở âu thứ mười một, nước cứ lên là vượt quá $L$ một chút. Ở một âu khác, có thể nước lúc nào cũng còn thiếu một chút.

![Hình 4. Hai cái kệ, một ở trên thói quen một chút, một ở dưới một chút. Vạch cam là lần pho mát bị ướt. Bên trái, các vạch cam có lúc hết, bên phải thì không.](figs/04-vi.svg)

Thế là cái kệ được dời lên $1{,}1$ mét. Ở độ cao đó, từ hồi 11 trở đi kệ luôn khô. Nếu chịu khó đợi qua hồi 100 thì chỉ cần $1{,}01$. Sợi dây cũng được đo theo cách ấy, nhưng từ phía dưới. Bây giờ đầu dây nằm thấp hơn $-1$ một chút.

## Gặp lại con hải âu

Trong câu chuyện về con hải âu, ta đã tìm những chỗ mà một phần của danh sách đi tới. Âu thứ mười một có hai chỗ như thế. Các hồi chẵn đi tới $1$, các hồi lẻ đi tới $-1$.

Liệu có phần nào đi tới một chỗ cao hơn $1$, chẳng hạn $1{,}2$ không? Không, vì chỉ có hữu hạn vạch nằm trên $1{,}1$, mà với chừng ấy vạch thì không ghép được một phần dài vô tận. Ngược lại, luôn có một phần đi tới chính $L$. Ta chọn một vạch cách $L$ chưa tới $\frac12$, rồi một vạch đến sau cách $L$ chưa tới $\frac13$, rồi một vạch sau nữa cách $L$ chưa tới $\frac14$. Hai dòng ở mục trước bảo đảm rằng lúc nào cũng còn vạch để chọn. Vậy *giới hạn trên là chỗ cao nhất mà một dãy con đi tới, còn giới hạn dưới là chỗ thấp nhất*. Nếu con hải âu có nhiều chỗ đậu trên tường thì đây là hai chỗ ngoài cùng.

![Hình 5. Các phần của một danh sách không yên đi về đâu. Chỗ cao nhất là giới hạn trên, chỗ thấp nhất là giới hạn dưới.](figs/05-vi.svg)

## Khi hai số là một

Giữa hai đường bậc thang $S_n$ và $I_n$ là khoảng mà nước còn chạy qua chạy lại. Ở âu thứ mười một, khoảng ấy không bao giờ hẹp hơn hai mét. Còn ở âu thứ tám, nơi những cái nĩa đều vừa, hai đường bậc thang chạy về cùng một độ cao, khoảng $0{,}693$. Mọi vạch về sau đều kẹt ở giữa, nên chỉ còn cách đi về đó theo.

| Danh sách | $\liminf$ | $\limsup$ | Có hội tụ không? |
|---|---:|---:|---|
| Âu thứ nhất, theo sách | 1,645 | 1,645 | có |
| Âu thứ tám, nước vào rồi ra | 0,693 | 0,693 | có |
| Con hải âu theo quy tắc | −0,5 | 0,5 | không |
| Âu thứ mười một | −1 | 1 | không |
| Âu thứ chín, những mẩu vụn | $\infty$ | $\infty$ | không, vượt mọi độ cao |

![Hình 6. Âu thứ tám và âu thứ mười một, mỗi âu với hai đường bậc thang. Bên trái, khoảng ở giữa khép lại, bên phải thì vẫn mở.](figs/06-vi.svg)

Một dãy bị chặn hội tụ khi và chỉ khi hai số này bằng nhau, và khi đó giá trị chung ấy là giới hạn. Nhờ vậy, một câu hỏi khó được tách thành hai câu dễ hơn. Ta không cần biết trước là có giới hạn hay không. Hai số kia thì lúc nào cũng có. Ta tính từng số, rồi đem so với nhau.

Hàng cuối dành cho mực nước không có cận trên nào. Khi đó người ta viết $\infty$, và ký hiệu ấy chỉ có nghĩa là không cái kệ nào đủ cao.

::: {.verse}
**Hai đường**

| Đường trên cao hạ xuống,
| Đường dưới thấp dâng lên.
| Nước chạy hoài ở giữa,
| Hết chạm dưới, chạm trên.
|
| Hai đường mà gặp nhau,
| Nước hết lối, đứng lại.
| Hai đường còn xa cách,
| Nước còn đi, đi mãi.
:::

## Con đường đã đi

![Hình 7. Từ miếng pho mát ướt đến hai con số mà dãy bị chặn nào cũng có.](figs/07-vi.svg)

Đến tối, ông Kolumm điền xong một tờ đơn mới cho văn phòng. Trên đó, mỗi âu trong mười một âu có hai ô, "thói quen thấp nhất" và "thói quen cao nhất". Với những âu chịu yên, hai ô ghi cùng một số. Với âu thứ chín, ông vẽ hai dấu vô cực. Cả tờ đơn không có chỗ nào ghi "đâu đó".

Rồi ông đặt mấy cái nĩa, danh sách các vạch và cái chuông lên bàn bếp, bảo rằng ông đi ngủ đây. Từ giờ ai muốn thì cứ việc rung chuông. Nếu cái chuông ở trong tay *bạn*, liệu bạn có tìm được ngay hồi chuông cần tìm không?

## Bí mật toán học

> **Giới hạn trên và giới hạn dưới.** Cho $(a_n)$ bị chặn, $S_n=\sup\{a_k:k\ge n\}$ và $I_n=\inf\{a_k:k\ge n\}$. Dãy $S_n$ giảm, dãy $I_n$ tăng, và
> $$\limsup_{n\to\infty}a_n=\lim_{n\to\infty}S_n,\qquad\liminf_{n\to\infty}a_n=\lim_{n\to\infty}I_n.$$
>
> **Viết bằng $\varepsilon$.** $L=\limsup a_n$ khi và chỉ khi với mỗi $\varepsilon>0$ ta có $a_n<L+\varepsilon$ kể từ một $N$ nào đó, và $a_n>L-\varepsilon$ với vô số $n$.
>
> **Dãy con.** $\limsup a_n$ là giới hạn lớn nhất của một dãy con hội tụ, $\liminf a_n$ là giới hạn nhỏ nhất.
>
> **Hội tụ.** Một dãy bị chặn hội tụ khi và chỉ khi $\liminf a_n=\limsup a_n$.

Cặp ngoặc $\{a_k:k\ge n\}$ chứa tất cả các vạch từ hồi $n$ trở đi. Nếu dãy không bị chặn trên, ta viết $\limsup a_n=\infty$, còn nếu dãy không bị chặn dưới, ta viết $\liminf a_n=-\infty$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $S_n$, cao nhất trong những gì còn chưa đến | Càng đợi lâu, kệ càng thấp | Biến một dãy nhảy nhót thành một dãy giảm |
| Giới hạn trên | Thói quen của nước | Có một con số cho cả thứ không có giới hạn |
| Cận trên đúng | Kỷ lục, cú nhảy của Oliver | Một buổi tối cũng đủ làm nó thay đổi |
| Trên $L+\varepsilon$ thì hiếm, trên $L-\varepsilon$ thì lặp lại mãi | Kệ nhích lên một sợi tóc, kệ hạ xuống một sợi tóc | Nhận ra con số từ các vạch |
| Hai số bằng nhau | Hai đường bậc thang gặp nhau | Chứng minh rằng có giới hạn |

## Thử nghĩ xem

1. Một danh sách được lập theo $a_n=(-1)^n+\frac1n$. Giới hạn trên và giới hạn dưới là bao nhiêu? Có khi nào danh sách xuống đến $-1$ không?
2. Với $a_n=1+\frac{(-1)^n}n$, kỷ lục, tức số lớn nhất trong tất cả, là bao nhiêu? Giới hạn trên là bao nhiêu? Danh sách có hội tụ không?
3. Một danh sách bị chặn có giới hạn trên bằng $3$. Các số có thể vượt quá $3{,}01$ hết lần này đến lần khác không? Còn $2{,}99$ thì sao? Có bắt buộc phải vượt không?

::: {.answers}
**Lời giải.** 1. Các hồi chẵn cho $1+\frac1n$ và đi tới $1$, các hồi lẻ cho $-1+\frac1n$ và đi tới $-1$. Đó là hai số cần tìm. Danh sách không bao giờ đến $-1$, lúc nào nó cũng ở trên một chút. 2. Kỷ lục là $\frac32$, ở $n=2$. Giới hạn trên là $1$, giới hạn dưới cũng là $1$. Danh sách hội tụ về $1$. 3. Vượt $3{,}01$ thì chỉ hữu hạn lần, theo dòng đầu với $\varepsilon=0{,}01$. Vượt $2{,}99$ hết lần này đến lần khác thì có thể, và còn bắt buộc, theo dòng thứ hai.
:::

## Ghi chú lịch sử

**Thói quen của biển.** Những người trông coi các trạm đo thủy triều dọc bờ biển nước Anh cũng phân biệt hai điều như thế. Với mỗi cảng, họ cho biết "mức triều thiên văn cao nhất", tức mực nước cao nhất có thể chờ đợi khi thời tiết trung bình, dù Mặt Trăng và Mặt Trời ở vị trí nào. Họ nói thêm rằng đó không phải là mức cao nhất trong mọi hoàn cảnh. Khi có gió và áp suất bất thường, nước dâng do bão có thể đẩy biển lên cao hơn. Vậy trên tường một bến cảng có hai vạch: biển thường lên đến đâu theo thói quen, và có lần nó đã lên đến đâu.

*Nguồn: National Tidal and Sea Level Facility, "Definitions of tidal levels and other parameters".*

**Hai cách viết và một cách đọc.** Hai số này được đặt tên bằng tiếng Latinh, limes superior và limes inferior. Trong sách, ta gặp $\limsup$ và $\liminf$, nhưng cũng gặp $\overline{\lim}$ và $\underline{\lim}$: gạch ở trên cho chỗ cao nhất, gạch ở dưới cho chỗ thấp nhất. Bách khoa toàn thư MathWorld còn chỉ cách đọc $\limsup$ trong tiếng Anh: "lim-soup". Mà soup trong tiếng Anh nghĩa là món súp. Cái tên ấy khá hợp với thứ cứ sóng sánh lên xuống trong hầm của ông Kolumm.

*Nguồn: "Upper and lower limits", Encyclopedia of Mathematics. E. W. Weisstein và T. Rowland, "Supremum Limit", MathWorld.*
