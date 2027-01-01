---
title: Tám điều luật trên một cây đinh
form: 2
quote: "Tớ đã lắc thử, đã soi lên đèn, đã hỏi han tử tế. Chẳng thấy chỉ về hướng nào cả."
by: "Oliver, nói về một công thức"
---

Một bộ số, một công thức và một mặt số thì có điểm gì chung? Bước qua cửa kho, hai bạn thấy ngay ít nhất một thứ mà chúng dùng chung, đó là một cây đinh.

Nhà kho không có cửa sổ. Ghế đẩu của ông Forsolk kê ngay trên ngưỡng cửa, nửa ngoài nửa trong, nên trong hay ngoài có việc ông cũng khỏi phải rời chỗ. Từ chỗ ông, ba dãy kệ chạy thẳng vào bóng tối. Kệ bên trái xếp những tờ phiếu, mỗi phiếu ghi hai con số. Kệ giữa xếp những công thức như $2+3x$ hay $1-3x+x^2$, dặn người ta phải làm gì với một số $x$, bất kể $x$ là số nào. Kệ bên phải cất các trạng thái của Số Tám. Đó là cỗ máy nằm dưới đáy Xưởng Tối: máy có tám mặt số, và mỗi nhịp của máy làm cả tám mặt số cùng đổi theo một quy luật cố định. Còn máy dùng để làm gì thì không ai biết.

Ba kệ khác nhau đến thế thì phải có ba tấm thẻ hướng dẫn mới phải. Vậy mà trên tường chỉ có một cây đinh, treo đúng một tấm thẻ. Trên thẻ có tám dòng, đầu thẻ có ai đó ghi: *Dùng cho cả ba kệ.*

![Hình 1. Bên trong nhà kho. Ba dãy kệ xếp ba loại đồ vật, và một tấm thẻ trên một cây đinh dùng cho tất cả.](figs/01-vi.svg)

Oliver phản đối. Ở tập A1, những thứ đem cộng và kéo giãn được gọi là vector, mà vector là mũi tên, ai chẳng biết. Cậu lấy một công thức trên kệ xuống, lắc lắc, giơ lên đèn soi xem đầu nhọn ở đâu. Không thấy gì. "Vậy đây đâu phải vector," cậu nói, "tấm thẻ treo nhầm đinh rồi."

Làm sao tám dòng chữ lại có thể đúng cùng lúc cho một tờ phiếu, một công thức và một cỗ máy?

## Đến kệ thì làm gì?

Giáo sư không hỏi những thứ kia là gì. Ông hỏi có thể làm gì với chúng. Theo lời ông Forsolk, ngày nào khách cũng chỉ đặt hai kiểu: "gộp hai thứ này lại" và "lấy thứ này gấp ba lên". Thế là Alice lấy ở mỗi kệ hai thứ rồi làm thử cả hai việc.

| Kệ | Thứ nhất | Thứ hai | Gộp lại | Gấp đôi thứ nhất |
|---|---|---|---|---|
| Bộ số | $(1,2)$ | $(3,1)$ | $(4,3)$ | $(2,4)$ |
| Công thức | $2+3x$ | $1-3x+x^2$ | $3+x^2$ | $4+6x$ |

Với bộ số, ta cộng từng vị trí. Với công thức, ta cộng các số đứng một mình với nhau, rồi các lượng của $x$, rồi các lượng của $x^2$. Với các mặt số, cô lấy trạng thái mà mặt nào cũng chỉ 1, và trạng thái của Số Tám đúng một nhịp sau đó. Quy luật của một nhịp khá ngắn. Mặt 1 nhận số của mặt 2, mặt 2 nhận số của mặt 3, còn mặt 3 và mặt 4 về 0. Mặt 5 nhận số đối của mặt 6, mặt 6 nhận số của mặt 5. Mặt 7 nhận số đối của mặt 8, mặt 8 nhận số của mặt 7 trừ số của mặt 8. Hai trạng thái ấy cũng cộng được, cứ từng mặt số một.

![Hình 2. Tám mặt số cùng chỉ 1, vẫn tám mặt số ấy sau một nhịp, và tổng của hai trạng thái, cộng từng mặt số một.](figs/02-vi.svg)

Không việc nào ở đây cần tới một đầu nhọn. Chỉ cần một phép cộng và một phép kéo giãn, miễn là cả hai đều cư xử tử tế: cộng cái nào trước cũng được, kéo giãn trước hay sau khi cộng cũng thế. Thế nào là "tử tế" thì tấm thẻ đã ghi rõ.

| | Điều luật | Nói theo kiểu nhà kho |
|---|---|---|
| 1 | $u+v=v+u$ | Lấy cái này trước hay cái kia trước đều được |
| 2 | $(u+v)+w=u+(v+w)$ | Gói hai thứ nào trước cũng được |
| 3 | $v+\mathbf 0=v$ | Có một thứ $\mathbf 0$ thêm vào mà như không |
| 4 | $v+(-v)=\mathbf 0$ | Thứ gì cũng có một thứ đối lại, gộp vào là hết |
| 5 | $a(u+v)=au+av$ | Kéo giãn cả gói, hay kéo giãn từng thứ trong gói, đều như nhau |
| 6 | $(a+b)v=av+bv$ | Gấp hai thêm gấp ba là gấp năm |
| 7 | $(ab)v=a(bv)$ | Gấp ba của gấp đôi là gấp sáu |
| 8 | $1v=v$ | Nhân với 1 thì vẫn là thứ ấy |

Ở đây $u$, $v$, $w$ là những thứ bất kỳ trên cùng một kệ, còn $a$ và $b$ là những số bất kỳ của một **trường**. Như ở truyện 1.1, trường là một tập hợp số trong đó chia được cho mọi số khác 0, chẳng hạn các số hữu tỉ, hay đồng hồ năm giờ.

Một chiếc kệ có phép cộng và phép kéo giãn tuân theo đủ tám điều luật được gọi là một **không gian vector** trên trường ấy, còn những thứ nằm trên kệ gọi là **vector**. Từ này chỉ có nghĩa như vậy. Mũi tên là vector vì mũi tên cộng được và kéo giãn được theo các luật này, và cũng chính vì thế mà một công thức là vector. Trong sách, loại công thức này tên là **đa thức**. Oliver đặt công thức về chỗ cũ và chúc ngủ ngon.

## Điều luật chẳng ai cần

Đọc đến dòng cuối thì cậu bật cười. Nhân với 1 thì vẫn là thứ ấy! Viết một câu như thế mà cũng được trả công à?

Giáo sư Abel không nói gì, chỉ xoay ngọn đèn đi một chút. Trong góc còn một chiếc kệ thứ tư, nhỏ xíu, không có thẻ. Trên kệ cũng xếp những phiếu ghi hai con số như kệ đầu tiên, và có ai đó đã chế cho kệ một cái máy kéo giãn. Máy nhân con số thứ nhất, còn con số thứ hai thì làm rơi tuột ra sau kệ:

$$c\cdot(x,y)=(cx,\,0)$$

![Hình 3. Chiếc kệ hỏng. Bảo máy gấp đôi (3, 2) thì máy trả về (6, 0). Ngay cả khi chỉ bảo nhân với 1, máy vẫn trả về (3, 0).](figs/03-vi.svg)

"Kỳ cục thật, nhưng chắc không phạm luật nào," Oliver nói. Alice dò tấm thẻ từng dòng một. Bốn dòng đầu chỉ nói về phép cộng, mà phép cộng thì vẫn đâu ra đấy. Với những dòng còn lại, cô viết ra cả hai vế, lấy $u=(x,y)$ và $v=(s,t)$.

| Điều | Vế trái | Vế phải | Có đúng không? |
|---|---|---|---|
| 5 | $a(u+v)=(ax+as,\,0)$ | $au+av=(ax+as,\,0)$ | đúng |
| 6 | $(a+b)u=(ax+bx,\,0)$ | $au+bu=(ax+bx,\,0)$ | đúng |
| 7 | $(ab)u=(abx,\,0)$ | $a(bu)=(abx,\,0)$ | đúng |
| 8 | $1u=(x,\,0)$ | $u=(x,\,y)$ | chỉ khi $y=0$ |

Vậy với cái máy này, bảy điều luật đều đúng, và chỉ điều thứ tám cho thấy máy làm mất một thứ.

::: {.verse}
**Điều luật thứ tám**

| Thứ gì nhân một vẫn y,
| Ai mà chẳng biết, viết chi thêm thừa.
| Ba, hai nằm đó, nhìn chưa?
| Nhân lên với một, hai vừa rơi ngay.
| Bảy điều kia đứng khoanh tay,
| Riêng điều thứ tám phơi bày lỗi ra.
:::

## Những thứ rơi khỏi kệ

Còn một điều kiện nữa, giấu ngay trong chữ "kệ". Cộng hay kéo giãn xong, kết quả vẫn phải nằm trên chính chiếc kệ ấy.

Oliver muốn dọn dẹp cho gọn, bèn xếp riêng lên một tấm ván mọi công thức có lũy thừa cao nhất đúng bằng $x^2$. Cậu để $x+x^2$ lên, để $1-x^2$ cạnh đó, rồi có khách tới mua gộp cả hai. Hai số hạng bình phương triệt tiêu nhau, còn lại $1+x$. Trong đó chẳng có $x^2$ nào, thế là rơi khỏi ván. Ngay cả $\mathbf 0$ cũng không có chỗ trên tấm ván này.

![Hình 4. Giá trị của hai công thức có lũy thừa cao nhất là 2, và giá trị của tổng. Đồ thị của tổng là một đường thẳng, nên tổng phải nằm ở tấm ván khác.](figs/04-vi.svg)

Tấm ván sẽ thành một không gian vector nếu ta xếp mọi công thức chỉ gồm $x^2$ và những lũy thừa thấp hơn. Một phần như thế của chiếc kệ lớn gọi là một **không gian con**. Ở đây không cần thử lại tám điều luật: những điều ấy đúng với mọi thứ trên kệ lớn, nên cũng đúng với những thứ trên tấm ván. Chỉ cần thử xem $\mathbf 0$ có ở đó không, và mọi tổng, mọi bội có còn nằm trên ván không. Nếu còn, ta nói tấm ván **đóng kín** đối với phép cộng và phép nhân với một số. Trên một tấm ván khác, cậu xếp mọi bộ hai số nguyên, và cho nhân với các số hữu tỉ. Ở đó một nửa của $(1,0)$ là $(\tfrac12,0)$, mà giữa các số nguyên thì không có chỗ cho bộ số này.

## Trên những số nào?

Trên cùng tấm thẻ có một dòng mà lúc đầu Alice không để ý: *Dùng các số:* rồi bỏ trống. Cô hỏi chỗ trống ấy có quan trọng không.

Có chứ. Lấy các cặp số trên đồng hồ năm giờ, và cũng dùng năm số ấy để nhân. Có $5\cdot5=25$ cặp như thế, nên cả không gian nằm gọn trên một trang giấy. Những bội của $(1,2)$ là gì? Gấp ba là $(3,6)$, mà 6 trên đồng hồ này là 1, vậy là $(3,1)$.

![Hình 5. Mọi bội của (1, 2). Bên trái, nhân với các số từ 0 đến 4 của đồng hồ, ta được năm điểm trong một mặt phẳng chỉ có 25 điểm. Bên phải, nhân với 0, 1, 2 và 3 theo cách thông thường, các điểm nằm trên một đường thẳng.](figs/05-vi.svg)

Trên $\mathbb F_5$, cặp số $(3,1)$ là một bội của $(1,2)$. Trên trường số hữu tỉ thì không. Vẫn tờ phiếu ấy, nhưng những số được phép dùng để nhân đã khác, nên không gian cũng khác. Vì vậy không ai nói "không gian vector các bộ số" mà không nói trên trường nào, và ông Forsolk không phát thứ gì khi chỗ trống chưa được điền. Phép khử, cách giải hệ phương trình ở A1, chỉ cần bốn phép tính, nên trên trường nào cũng dùng được.

## Vì sao tám điều luật đáng được treo lên

Giả sử ta chứng minh được một điều mà chỉ dùng tám dòng này, ngoài ra không dùng gì khác. Thế là chứng minh một lần mà dùng cho mọi kệ, kể cả những kệ chưa ai đóng. Alice thử luôn. Có phải 0 nhân với thứ gì cũng ra $\mathbf 0$?

$$0v=(0+0)v=0v+0v$$

Đây là điều 6. Cộng thứ đối lại của $0v$ vào cả hai vế, ta còn $\mathbf 0=0v$. Với bộ số thì nhìn qua cũng thấy. Nhưng bây giờ điều này đúng cả với công thức, cả với mặt số của Số Tám. Cũng theo cách ấy, $v+(-1)v=(1-1)v=0v=\mathbf 0$, nên $(-1)v$ là một thứ đối lại của $v$. Ở đây phải nhờ tới điều 8, vì chính điều ấy cho phép viết $v$ thành $1v$. Mà thứ đối lại thì chỉ có một. Nếu $v+w=\mathbf 0$ và $v+w'=\mathbf 0$ thì $w=w+(v+w')=(w+v)+w'=w'$. Vậy $(-1)v=-v$.

![Hình 6. Chứng minh chỉ dùng tám điều luật thì làm một lần, và chiếc kệ nào tuân theo tám điều luật cũng được dùng.](figs/06-vi.svg)

Bởi vậy người ta tìm xem tấm thẻ này còn treo được ở những kệ nào nữa.

| Thứ gì | Tổng | Bội | Trường |
|---|---|---|---|
| Âm thanh, tức là áp suất không khí theo thời gian | hai âm cùng vang lên | vẫn âm ấy, to hơn hay nhỏ hơn | số thực |
| Trạng thái của Số Tám | cộng từng mặt số | mọi mặt số nhân với cùng một số | số hữu tỉ |
| Nghiệm của $x+y+z=0$ | vẫn là nghiệm | vẫn là nghiệm | trường nào cũng được |
| Bộ gồm các số 0 và 1 trên đồng hồ hai giờ | ở mỗi vị trí, $1+1=0$ | chỉ nhân với 0 và 1 | $\mathbb F_2$, gồm hai số 0 và 1 của đồng hồ ấy |

Bàn trộn âm thanh chạy được là nhờ dòng đầu tiên. Không khí tự cộng hai âm thanh lại với nhau, và mọi điều đã chứng minh cho vector đều dùng được cho âm nhạc.

## Con đường đã đi

![Hình 7. Con đường của truyện này. Hai phép thử ở giữa là hai phép thử mà Oliver và Alice đã phải dùng tới.](figs/07-vi.svg)

::: {.verse}
**Vector là gì?**

| Không cần có đầu nhọn,
| Chẳng cần chỉ về đâu.
| Miễn cộng và co giãn
| Đúng tám luật từng câu.
|
| Bộ số hay công thức,
| Tiếng đàn hay tiếng chim,
| Tám điều luật đều thuận,
| Vector đấy, khỏi tìm.
:::

Alice treo tấm thẻ lại lên đinh. Rồi cô đi dọc theo kệ công thức, một tay lần trên mặt gỗ. Sau $x^2$ là $x^3$, sau $x^{40}$ là $x^{41}$. Cô đi một lúc lâu mà kệ vẫn chưa hết. Dưới sàn đặt chiếc giỏ cho khách, và là một chiếc giỏ nhỏ. Kệ thì dài vô tận, giỏ thì chỉ đựng được chừng ấy, vậy lấy đồ kiểu gì đây?

## Bí mật toán học

> Cho $F$ là một trường. Một **không gian vector trên trường $F$** là một tập hợp $V$, trong đó với mọi $u,v$ thuộc $V$ có tổng $u+v$ thuộc $V$, và với mọi $a$ thuộc $F$, mọi $v$ thuộc $V$ có bội $av$ thuộc $V$, sao cho với mọi $u,v,w$ thuộc $V$ và mọi $a,b$ thuộc $F$:
>
> 1. $u+v=v+u$
> 2. $(u+v)+w=u+(v+w)$
> 3. có một phần tử $\mathbf 0$ thuộc $V$ sao cho $v+\mathbf 0=v$ với mọi $v$
> 4. với mỗi $v$ có một phần tử $-v$ thuộc $V$ sao cho $v+(-v)=\mathbf 0$
> 5. $a(u+v)=au+av$
> 6. $(a+b)v=av+bv$
> 7. $(ab)v=a(bv)$
> 8. $1v=v$
>
> Các phần tử của $V$ gọi là **vector**, các phần tử của $F$ gọi là **vô hướng**.
>
> **Hệ quả:** trong mọi không gian vector, $0v=\mathbf 0$ và $(-1)v=-v$.
>
> **Không gian con:** một phần $W$ của $V$, với cùng phép cộng và cùng phép nhân, là một không gian vector khi và chỉ khi $\mathbf 0$ thuộc $W$ và mọi tổng $u+v$, mọi bội $av$ của các phần tử thuộc $W$ lại thuộc $W$.
>
> **Ví dụ:** $F^n$, tập hợp các bộ gồm $n$ số của $F$, và $F[x]$, tập hợp các đa thức của $x$ có hệ số thuộc $F$. Một đa thức chính là bộ các hệ số của đa thức ấy.

Cách đọc các ký hiệu: $u,v,w$ là vector, $a,b$ là số. Số $0$ và vector $\mathbf 0$ là hai thứ khác nhau, và trong $0v=\mathbf 0$ có mặt cả hai. Ở điều 6, dấu cộng bên trái cộng hai số, dấu cộng bên phải cộng hai vector. Dấu ngoặc vuông trong $F[x]$ cho biết $x$ là một ký hiệu để tính toán.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian vector | Một tấm thẻ trên một cây đinh | Chứng minh một lần cho bộ số, công thức, âm thanh và mặt số |
| Vector | Thứ nằm trên một chiếc kệ như thế, có đầu nhọn hay không cũng được | Để cộng và kéo giãn |
| Điều 8 | Cái máy làm rơi số 2 | Một điều luật nghe như đùa vẫn có thể cần thiết |
| Đóng kín | Tổng rơi khỏi tấm ván | Phép thử đầu tiên cho mỗi chiếc kệ mới |
| Trên trường $F$ | Chỗ trống ở đầu tấm thẻ | Nói rõ được nhân với những số nào |

## Thử nghĩ xem

1. Một cái máy khác thì giữ lại số thứ hai: $c\cdot(x,y)=(cx,y)$. Điều luật nào bắt được máy này?
2. Trên đồng hồ hai giờ, công thức $x+x^2$ cho giá trị nào khi $x=0$ và khi $x=1$? Đó có phải là công thức $\mathbf 0$ không?
3. Hãy giải hệ $x+2y=1$ và $2x+y=1$ trên đồng hồ năm giờ.

::: {.answers}
**Lời giải.** 1. Điều 6. Với $a=b=1$, vế trái là $2(x,y)=(2x,y)$, vế phải là $(x,y)+(x,y)=(2x,2y)$. Hai vế khác nhau khi $y$ khác 0. Các điều 5, 7 và 8 vẫn đúng. 2. Ta được $0+0=0$ và $1+1=0$. Mọi giá trị đều là 0, nhưng công thức này không phải $\mathbf 0$, vì công thức ghi "một $x$ và một $x^2$". Trên kệ xếp công thức chứ không xếp giá trị. Trên trường số hữu tỉ, ta không bao giờ gặp sự khác nhau này. Có vô hạn số hữu tỉ, mà công thức nào khác $\mathbf 0$ cũng chỉ cho giá trị 0 với hữu hạn số $x$. (Nửa sau này ở đây ta tạm tin.) 3. Lấy phương trình thứ hai trừ hai lần phương trình thứ nhất: $-3y=-1$, tức là $3y=1$. Nghịch đảo của 3 là 2, nên $y=2$ và $x=1-4=-3=2$. Thử lại: $2+4=6$ và $4+2=6$, cả hai đều là 1.
:::

## Ghi chú lịch sử

**Tấm thẻ của Peano.** Bảng luật đầu tiên thuộc loại này nằm trong cuốn "Calcolo geometrico" của Giuseppe Peano, in ở Torino năm 1888. Trong đó có luật $a+b=b+a$, có luật nói rằng một số nhân được phân phối vào tổng, và có cả luật $1a=a$. Peano kể tên những người đi trước mà ông học theo: Leibniz, Möbius, Grassmann và Hamilton. Ông cũng biết rằng các đa thức tuân theo những luật ấy. Suốt nhiều năm cuốn sách ít được ai để ý. Trong thập niên 1890, Salvatore Pincherle nghiên cứu các toán tử trên những không gian vô tận, nhưng không dựa vào Peano. Đến luận án năm 1920, Stefan Banach lại đặt những luật như vậy lên đầu, vì ông cần chúng cho các không gian gồm những hàm số.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Abstract linear spaces", MacTutor, University of St Andrews.*
