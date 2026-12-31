---
title: Một ngày cho cả thung lũng
form: 2
quote: "Tôi sơn hết trong một buổi sáng, bằng không thì thôi. Con ngựa của tôi cũng nghĩ thế."
by: "Bác thợ sơn, trong một bức thư"
---

Bác thợ sơn viết thư lên mặt sau tờ hóa đơn mua sơn xanh. Bác sẽ đến đúng một lần, bác viết, trong đúng một ngày. Mỗi thung lũng bác mang theo một tấm khuôn cắt sát theo bản vẽ, rồi áp khuôn vào mô hình. Chỗ nào mô hình cách khuôn từ một xentimét trở lên, sơn sẽ chảy vào khe hở. "Vậy hãy hẹn cho tôi một ngày," bức thư kết thúc, "mà từ ngày ấy trở đi cả thung lũng đều khớp khuôn. Đến muộn hơn cũng phải khớp, vì tôi hay đến muộn."

Trong sân có hai tấm ván đang chờ bác. Tấm thứ nhất dài một mét, là tấm có vách đá. Tối nào bác Vessolm cũng nạo tấm này, nên ngày $n$ độ cao tại chỗ $x$ là $x^n$. Trong bản vẽ của thung lũng hoàn thành, mọi chỗ trước mép cuối cao 0, riêng mép cuối cao 1.

Tấm thứ hai là một hẻm núi, dài hai mét, từ $-1$ đến 1. Theo bản vẽ, hai sườn đi thẳng xuống và gặp nhau ở đáy, tại $x=0$, thành một chữ V nhọn: tại chỗ $x$, độ cao là $|x|$. Thạch cao ướt thì không ai nặn được cạnh nhọn như thế. Cho nên ngày $n$, bác Vessolm làm một mô hình đáy tròn có độ cao $\sqrt{x^2+\frac1{n^2}}$, và mỗi ngày chỗ tròn lại nhỏ đi. Vị trí và độ cao đều tính bằng mét.

![Hình 1. Hẻm núi. Bản vẽ là chữ V nhọn, còn mô hình ngày 1, ngày 3 và ngày 10 nằm phía trên, đáy tròn.](figs/01-vi.svg)

## Chỗ chậm nhất

Cậu Oliver nhận tấm ván có vách đá. Cậu lập một danh sách, ghi ngày đầu tiên mà độ cao tại mỗi chỗ chưa đến một phần mười mét.

| Vị trí | 0,5 | 0,9 | 0,99 | 0,999 |
|---|---:|---:|---:|---:|
| Xong từ ngày | 4 | 22 | 230 | 2302 |

"Chỗ nào rồi cũng có ngày xong," cậu nói. "Mình hỏi hết các chỗ, lấy ngày muộn nhất, rồi mời bác thợ sơn."

Với bốn cái ghim thì đúng. Ngày muộn nhất trong bốn ngày là ngày 2302, và từ hôm đó cả bốn chỗ đều xong. Nhưng tấm ván đâu chỉ có bốn chỗ. Giữa cái ghim cuối và mép ván luôn còn một chỗ khác, chỗ ấy cần nhiều ngày hơn. Danh sách đầy đủ gồm vô số ngày, và trong đó không có ngày nào muộn nhất.

Cô bé Alice hỏi ngược lại. Cô nêu trước một ngày, chẳng hạn ngày 22, rồi đi tìm một chỗ còn chậm. Mô hình của ngày ấy đi từ độ cao 0 lên độ cao 1 mà không có bước nhảy, nên phải có chỗ cao đúng 0,1 (Chương 6). Cô tìm thấy chỗ ấy ở khoảng 0,901. Đến ngày 230 thì chỗ ấy ở khoảng 0,990, đến ngày 2302 thì ở khoảng 0,999. Cái chỗ chậm chân ấy cứ lùi dần về phía mép, nhưng ngày nào cũng có một chỗ như thế. Ta gọi đó là **kẻ đến muộn**.

![Hình 2. Ngày nào cũng còn một chỗ trước mép cuối cao một phần mười mét. Chỗ ấy dịch sang phải chứ không mất đi.](figs/02-vi.svg)

Khe hở một phần mười mét còn chẳng xong, huống chi bác thợ sơn chỉ cho hở chưa đến một xentimét. Với tấm ván có vách đá, chẳng có ngày nào để viết vào thư trả lời.

## Ai nói trước?

Mấu chốt là ai nói trước. Có người đã cho biết khe hở được phép rộng bao nhiêu, chẳng hạn một xentimét. Trong trò chơi thứ nhất, một người bạn nêu một chỗ, rồi bạn nêu một ngày mà từ đó trở đi khe hở tại chỗ ấy hẹp hơn mức cho phép. Bạn đã biết chỗ ấy ở đâu, nên chỗ chậm thì bạn hẹn ngày muộn. Nếu với mức cho phép nào, với chỗ nào bạn cũng thắng, các mô hình **hội tụ điểm**.

Trong trò chơi thứ hai, bạn phải nêu ngày trước. Sau đó người kia đi dọc tấm ván, tìm một chỗ mà vào ngày ấy hay một ngày muộn hơn, mô hình còn cách bản vẽ quá xa. Nếu bạn thắng cả trò này, dù khe hở cho phép hẹp đến đâu, thì các mô hình **hội tụ đều**: một ngày dùng chung cho mọi chỗ. Bác thợ sơn chơi trò thứ hai.

Ở Truyện 14.1, câu hỏi là trong hai giới hạn, cái nào chạy trước. Ở đây không có gì chạy cả. Câu hỏi là ai phải nói trước, và ai được trả lời sau.

Với hẻm núi thì bạn thắng. Hãy vẽ một tam giác vuông có hai cạnh ngắn là $|x|$ và $\frac1n$. Cạnh dài bằng $\sqrt{x^2+\frac1{n^2}}$, đúng là độ cao của mô hình. Đi theo cạnh dài là đi đường thẳng, nên không thể dài hơn đi vòng qua hai cạnh ngắn. Vì thế

$$|x|\le\sqrt{x^2+\tfrac1{n^2}}\le|x|+\tfrac1n.$$

Khe hở giữa mô hình và bản vẽ nhiều nhất là $\frac1n$, và trong con số ấy không còn $x$ nữa. Ngày 100, khe hở nhiều nhất là một xentimét. Từ ngày 101 thì chưa đến một xentimét, bác thợ sơn bắt đầu từ chỗ nào cũng được.

![Hình 3. Độ cao của mô hình là cạnh dài của một tam giác vuông. Cạnh dài hơn cạnh ngắn này nhiều nhất là một đoạn bằng cạnh ngắn kia. Hình vẽ cho ngày 10 và $x=0{,}24$.](figs/03-vi.svg)

::: {.verse}
**Điều kiện của bác thợ sơn**

| Chỗ khô nhanh, khô chậm,
| Kể với tôi làm chi.
| Tôi chỉ có một buổi,
| Sơn xong rồi tôi đi.
|
| Hẹn ngày cho tôi trước,
| Rồi tôi dò khắp nơi.
| Không chỗ nào còn hở
| Thì tôi sơn một hơi.
:::

## Mỗi ngày một con số

Không cần phải hỏi lần lượt vô số chỗ. Mỗi ngày chỉ cần một con số, là *khe hở lớn nhất* giữa mô hình và bản vẽ trên cả tấm ván. Nếu không có khe hở nào lớn nhất, ta lấy cái trần thấp nhất nằm trên mọi khe hở, tức cận trên đúng (Chương 1). Các mô hình hội tụ đều khi và chỉ khi dãy những con số này tiến về 0. Ở hẻm núi, khe hở lớn nhất nằm dưới đáy và bằng $\frac1n$.

| Khe hở của hẻm núi | tại 0 | tại 0,1 | tại 0,5 | tại 1 | lớn nhất |
|---|---:|---:|---:|---:|---:|
| Ngày 1 | 1,000 | 0,905 | 0,618 | 0,414 | 1 |
| Ngày 10 | 0,100 | 0,041 | 0,010 | 0,005 | 0,1 |
| Ngày 100 | 0,010 | 0,000 | 0,000 | 0,000 | 0,01 |

Còn trên tấm ván có vách đá, khe hở ngay tại mép cuối bằng 0, nhưng sát mép thì có những độ cao gần 1 bao nhiêu cũng được. Ngày nào cái trần thấp nhất cũng là 1.

Bác Vessolm không thích vứt ván đi. Bác cưa bỏ mười xentimét cuối. Trên khúc còn lại, từ 0 đến 0,9, chỗ chậm nhất bây giờ là một chỗ có thật, chính là mép mới, với khe hở $0{,}9^n$. Số này tiến về 0. Từ ngày 44, khe hở chưa đến một xentimét, và bác thợ sơn đến được rồi. Cũng như vậy, mỗi khúc từ 0 đến một chỗ $a$ trước mép cũ đều có ngày của mình, nhưng ngày ấy tùy theo $a$. Gộp hết các khúc ấy lại thì được cả tấm ván trừ mép cuối, và cho cả tấm thì vẫn không có ngày nào, vì ngày nào kẻ đến muộn cũng đứng trên đó.

![Hình 4. Khe hở lớn nhất của từng ngày. Với hẻm núi và với tấm ván đã cưa, số này tiến về 0. Với cả tấm ván có vách đá, số này đứng yên ở 1.](figs/04-vi.svg)

## Con chuột chũi

Có phải lần nào cũng tại vách đá không? Sau nhà kho còn một tấm ván thứ ba, dài một mét, đáng lẽ chỉ là một nền phẳng. Một con chuột chũi đã dọn vào ở trong thạch cao. Ngày $n$, độ cao là

$$h_n(x)=\frac{nx}{1+n^2x^2}.$$

| Ngày | tại 0,05 | tại 0,2 | tại 0,5 | tại 1 | lớn nhất |
|---:|---:|---:|---:|---:|---:|
| 1 | 0,050 | 0,192 | 0,400 | 0,500 | 0,5 |
| 5 | 0,235 | 0,500 | 0,345 | 0,192 | 0,5 |
| 20 | 0,500 | 0,235 | 0,099 | 0,050 | 0,5 |
| 100 | 0,192 | 0,050 | 0,020 | 0,010 | 0,5 |

Trong cột nào, các số rồi cũng giảm. Tại một chỗ $x>0$, độ cao nhiều nhất là $\frac{nx}{n^2x^2}=\frac1{nx}$, mà số này tiến về 0. Tại $x=0$ thì ngày nào độ cao cũng bằng 0. Vậy bản vẽ là một nền phẳng, không hề có chỗ rách.

Nhưng hãy nhìn cột cuối. Đặt $u=nx$, độ cao thành $\frac{u}{1+u^2}$. Bình phương $(1-u)^2$ không bao giờ âm, nên $2u\le1+u^2$, và độ cao nhiều nhất là $\frac12$. Khi $u=1$, tức là tại chỗ $\frac1n$, độ cao đúng bằng $\frac12$. Ngày nào trên ván cũng có một cái ụ cao nửa mét, mỗi ngày một gần mép trái hơn. Chỗ nào rồi cũng có ngày thoát được cái ụ, nhưng cả tấm ván thì không có ngày nào.

![Hình 5. Tấm ván của con chuột chũi. Cái ụ giữ nguyên độ cao nửa mét và dời dần về mép trái.](figs/05-vi.svg)

## Khi chưa có bản vẽ

Có khi ta chưa biết bản vẽ, chỉ có một chồng mô hình. Khi ấy có thể đem các mô hình so với nhau. Hãy úp hai mô hình muộn của hẻm núi lên nhau, ngày 100 và ngày 400. Hai mô hình cách nhau xa nhất ở đáy: một cái cao 1 xentimét, cái kia cao $\frac14$, nên khe hở là $\frac34$. Từ ngày 100, *hai mô hình bất kỳ* ở đâu cũng cách nhau chưa đến một xentimét, từ ngày 1000 thì chưa đến một milimét. Biết được điều đó mà không cần đến bản vẽ.

Giả sử ai nêu độ rộng nào ta cũng làm được như thế. Khi đó có một bản vẽ, và các mô hình hội tụ đều đến bản vẽ ấy.

Lý do có sẵn từ Chương 3. Tại mỗi chỗ, các độ cao về sau gần nhau bao nhiêu cũng được. Dãy số như thế gọi là dãy Cauchy, và dãy Cauchy có giới hạn. Các giới hạn ấy làm thành bản vẽ. Bây giờ lấy một mô hình muộn, so với mọi mô hình về sau. Không chỗ nào hai bên cách nhau quá độ rộng đã nêu. Cho mô hình về sau đi đến giới hạn thì được bản vẽ, mà "nhiều nhất" thì còn giữ được. Vậy mô hình ta đã lấy cách bản vẽ nhiều nhất bằng độ rộng ấy, ở mọi chỗ.

Máy tính bỏ túi cũng cần một lời hứa chung cho mọi chỗ. Nếu máy tính $\sin x$ bằng $x-\frac{x^3}6$ cho các góc từ 0 đến 0,5, thì máy đâu biết người khách tới sẽ bấm góc nào. Nhưng số hạng tiếp theo của đa thức dài vô tận là $\frac{x^5}{120}$, và sai lệch không lớn hơn số hạng ấy (Chương 9). Tại 0,5 số hạng này khoảng 0,00026, góc nhỏ hơn thì còn nhỏ hơn nữa. Vậy có một con số cho mọi góc: không góc nào sai quá 0,0003.

## Con đường đã đi

![Hình 6. Cùng một khe hở, hai thứ tự lượt đi. Chỉ một trong hai ngả dẫn đến chỗ bác thợ sơn.](figs/06-vi.svg)

Bác Vessolm viết thư trả lời: hẻm núi thì từ ngày 101, tấm ván ngắn thì từ ngày 44. Về vách đá, bác không viết chữ nào. Tối hôm ấy bác đóng lên cổng một tờ giấy: *Ai đem tới những mô hình không có bước nhảy, có một ngày chung cho mọi chỗ, mà bản vẽ lại có vách đá, tôi tặng con dao nạo tốt nhất của tôi.* Liệu có ai lấy được con dao ấy không?

## Bí mật toán học

> **Hội tụ đều.** Các hàm số $f_n$ trên tập $D$ hội tụ đều đến $f$ nếu với mỗi $\varepsilon>0$ có một $N$ sao cho $|f_n(x)-f(x)|<\varepsilon$ với mọi $n\ge N$ *và mọi* $x$ thuộc $D$. Số $N$ được phép phụ thuộc vào $\varepsilon$, nhưng không phụ thuộc vào $x$.
>
> **Mỗi ngày một con số.** Đặt $M_n=\sup_{x\in D}|f_n(x)-f(x)|$. Dãy $f_n$ hội tụ đều đến $f$ trên $D$ khi và chỉ khi $M_n\to0$.
>
> **Không cần biết giới hạn (Cauchy).** Dãy $f_n$ hội tụ đều trên $D$ đến một hàm số nào đó khi và chỉ khi với mỗi $\varepsilon>0$ có một $N$ sao cho $|f_m(x)-f_n(x)|<\varepsilon$ với mọi $m,n\ge N$ và mọi $x$ thuộc $D$.
>
> **Hội tụ đều mạnh hơn.** Hội tụ đều kéo theo hội tụ điểm đến cùng hàm số $f$. Chiều ngược lại không đúng: xem $x^n$ trên $[0;1)$ và $\frac{nx}{1+n^2x^2}$ trên $[0;1]$.

Hãy đọc $f_n$ là mô hình của ngày $n$, $f$ là bản vẽ, còn $\varepsilon$ là khe hở được cho phép. Trong ô thứ nhất, ngày $N$ được nêu trước vị trí $x$. Toàn bộ khác biệt so với Truyện 14.1 nằm ở thứ tự này. Ký hiệu $\sup$ là cận trên đúng, cái trần thấp nhất trên mọi khe hở của một ngày. Nói "hội tụ đều" thì luôn phải kèm theo tập $D$: trên $[0;\,0{,}9]$ các hàm số $x^n$ hội tụ đều, trên $[0;1)$ thì không.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Hội tụ đều | Bác thợ sơn đến một lần cho mọi chỗ | Có một lời hứa dùng cho cả tấm ván |
| Ai nói trước? | Nêu chỗ rồi mới nêu ngày, hay nêu ngày trước | Phân biệt hai kiểu hội tụ |
| Khe hở lớn nhất | Khe hở dưới đáy hẻm núi | Kiểm tra bằng mỗi ngày một con số |
| Kẻ đến muộn | Chỗ cao 0,1 lùi dần về mép ván | Chứng tỏ không ngày nào dùng chung được |
| Con chuột chũi | Cái ụ cao nửa mét dời về bên trái | Nhớ rằng không có vách đá vẫn có thể hỏng |
| Hai mô hình muộn bất kỳ | Hai mô hình úp lên nhau, không có bản vẽ | Tìm ra một giới hạn chưa ai biết |

## Thử nghĩ xem

1. Ngày $n$, một mô hình dài một mét có độ cao $x/n$ tại chỗ $x$. Khe hở lớn nhất so với bản vẽ là bao nhiêu, và có ngày chung cho mọi chỗ không?
2. Vẫn mô hình ấy, nhưng trên một tấm ván không có điểm cuối, với mọi $x\ge0$. Lần này bác thợ sơn bảo sao?
3. Trên một tấm ván chỉ có ba chỗ 0,2; 0,5 và 0,9, có những mô hình hội tụ điểm. Các mô hình ấy có chắc chắn hội tụ đều ở đó không?

::: {.answers}
**Lời giải.** 1. Bản vẽ là 0, và khe hở lớn nhất nằm ở mép cuối, bằng $\frac1n$. Số này tiến về 0, nên khe hở cho phép hẹp đến đâu cũng có một ngày chung. 2. Ngày $n$, chỗ $x=n$ vẫn cao 1. Các khe hở của một ngày chẳng có cái trần nào, nên các mô hình hội tụ điểm mà không hội tụ đều. 3. Có. Mỗi chỗ có một ngày, và ngày muộn nhất trong ba ngày dùng được cho cả ba chỗ. Đó chính là cách của Oliver, và khi chỉ có hữu hạn chỗ thì cách ấy đúng.
:::

## Ghi chú lịch sử

**Một ý, bốn người.** George Gabriel Stokes viết về sự khác nhau này năm 1847, Philipp Ludwig von Seidel năm 1848, còn Augustin-Louis Cauchy năm 1853. Karl Weierstrass thì sớm hơn: ông đã dùng hội tụ đều trong một bài về chuỗi lũy thừa viết năm 1841. Tên gọi cũng do ông đặt. Nhưng hồi ấy ông không công bố bài này, nên những người kia không thể biết. Seidel sống ở Munich, tại đó ông còn nghiên cứu sai số của thấu kính và thiên văn học.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (U)", và "Philipp Ludwig von Seidel", MacTutor History of Mathematics Archive.*
